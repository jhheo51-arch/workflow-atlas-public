"""Saved PPTX evidence checks. Does not perform or replace a mouse test.

Run: python checks/verify.py (requires Pillow and numpy).
"""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,zipfile
import numpy as np
from PIL import Image

root=Path(__file__).resolve().parent.parent
files={'original':root.parent/'training-waitlist-first/report.pptx','revised':root/'report.pptx'}
for variant in ['original','revised']:
    for unit in 'ABCD': files[f'{variant}-{unit}']=root/f'tests/{variant}-{unit}.pptx'
records={}
with tempfile.TemporaryDirectory() as temp:
    for name,path in files.items():
        output=Path(temp)/(name+'.json')
        subprocess.run([sys.executable,str(root/'checks/inspect_group_motion.py'),str(path),'--output',str(output)],check=True,capture_output=True)
        records[name]={o['name']:o for o in json.loads(output.read_text(encoding='utf-8'))['3']}

units={'A':'업무A_대기자와자리확인','B':'업무B_제안과응답대기','C':'업무C_참가확정','D':'업무D_제안종료'}
result={'date':'2026-12-08','application':'Windows PowerPoint 16.0','input':'Actual pointer click and drag via computer-use tools; COM used for saving copies, reopening and PNG export, not test movement.',
        'hashes':{n:hashlib.sha256(p.read_bytes()).hexdigest() for n,p in files.items()},'tests':[]}
for variant in ['original','revised']:
    for unit,group in units.items():
        start,end=records[variant],records[f'{variant}-{unit}']
        dx=end[group]['x_pt']-start[group]['x_pt']; dy=end[group]['y_pt']-start[group]['y_pt']
        assert abs(dx)>5 and abs(dy)>5
        motion=[];connections=[]
        for name,old in start.items():
            new=end[name]
            if old['type']=='cxnSp':
                assert (old['start'],old['end'])==(new['start'],new['end'])
                connections.append({'name':name,'start':new['start'],'end':new['end']})
                continue
            if 'text' in old: assert old['text']==new['text']
            if 'x_pt' not in old: continue
            moved=(name==group or group in old['parents'])
            odx=new['x_pt']-old['x_pt'];ody=new['y_pt']-old['y_pt']
            assert abs(odx-(dx if moved else 0))<.002,(name,odx,dx)
            assert abs(ody-(dy if moved else 0))<.002,(name,ody,dy)
            assert abs(new['w_pt']-old['w_pt'])<.002
            assert abs(new['h_pt']-old['h_pt'])<.002
            if moved: motion.append({'name':name,'text':old.get('text'),'dx_pt':round(odx,4),'dy_pt':round(ody,4)})
        assert len(connections)==4
        result['tests'].append({'version':variant,'unit':unit,'motion':motion,'connections':connections,'saved_copy_reopened':True,'screenshot':f'ui/{variant}-{unit}.png','render':f'tests/{variant}-{unit}.png'})

# Approximate solid-pixel clearance within the three observed problem corridors.
# Rectangle coordinates refer to the original 1280x720 PNG. Body borders are excluded.
rois={'A':(375,250,487,335),'B':(349,245,462,320),'D':(610,405,851,468)}
result['clearance_method']={'resolution':[1280,720],'text_rgb':[25,51,77],'line_rgb':[34,86,143],'per_channel_tolerance_exclusive':5,'distance':'minimum Euclidean distance between selected solid pixel centers; excludes antialiased fringe','scope':'three problem corridors, not a whole-slide automated overlap detector'}
result['clearances']=[]
for variant in ['original','revised']:
    for unit,roi in rois.items():
        arr=np.array(Image.open(root/f'tests/{variant}-{unit}.png').convert('RGB').crop(roi)).astype(int)
        text=np.argwhere(np.max(np.abs(arr-np.array([25,51,77])),axis=2)<5)
        line=np.argwhere(np.max(np.abs(arr-np.array([34,86,143])),axis=2)<5)
        assert len(text)>0 and len(line)>0
        gap=float(np.sqrt(((text[:,None,:]-line[None,:,:])**2).sum(axis=2).min()))
        if variant=='revised': assert gap>=8,(unit,gap)
        result['clearances'].append({'version':variant,'unit':unit,'roi':roi,'approximate_gap_px':round(gap,2)})
with zipfile.ZipFile(files['original']) as old,zipfile.ZipFile(files['revised']) as new:
    changed=[n for n in old.namelist() if old.read(n)!=new.read(n)]
    assert set(old.namelist())==set(new.namelist())
    assert changed==['ppt/slides/slide3.xml'],changed
    result['changed_package_parts']=changed
changes=[]
for name,old in records['original'].items():
    new=records['revised'][name]
    if old!=new: changes.append({'name':name,'before':old,'after':new})
assert {c['name'] for c in changes}=={'A_자리있음','B_종료조건'}
result['baseline_changes']=changes
(root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS: 8 saved mouse-test files, all owned objects and 4 connector targets; 3 revised clearances >= 8px; only 2 baseline labels changed.')
