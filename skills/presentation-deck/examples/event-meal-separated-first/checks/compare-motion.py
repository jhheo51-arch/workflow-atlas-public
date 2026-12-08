"""Compare a first-submission PPTX against an independently mouse-moved copy.
No editing or motion is performed here. Input: before after slide group output.
"""
import sys,json,subprocess,tempfile,hashlib
from pathlib import Path
before,after,slide,group,output=sys.argv[1:]
helper=Path(__file__).with_name('inspect_group_motion.py')
records=[]
with tempfile.TemporaryDirectory() as tmp:
 for i,ppt in enumerate([before,after]):
  inv=Path(tmp)/f'{i}.json'
  subprocess.run([sys.executable,str(helper),ppt,'--output',str(inv)],check=True,capture_output=True)
  records.append({r['name']:r for r in json.loads(inv.read_text(encoding='utf8'))[slide]})
old,new=records
assert set(old)==set(new)
dx=new[group]['x_pt']-old[group]['x_pt'];dy=new[group]['y_pt']-old[group]['y_pt']
assert abs(dx)+abs(dy)>1,'No meaningful movement detected'
result={'before_sha256':hashlib.sha256(Path(before).read_bytes()).hexdigest(),'after_sha256':hashlib.sha256(Path(after).read_bytes()).hexdigest(),'slide':int(slide),'group':group,'dx_pt':round(dx,4),'dy_pt':round(dy,4),'objects':[],'connectors':[]}
for n,a in old.items():
 b=new[n]
 if a['type']=='cxnSp':
  equal=(a['start'],a['end'])==(b['start'],b['end'])
  assert equal,(n,'connection changed')
  result['connectors'].append({'name':n,'start':b['start'],'end':b['end'],'preserved':equal})
  continue
 if 'text' in a:assert a['text']==b['text']
 if 'x_pt' not in a:continue
 owned=n==group or group in a['parents']
 mx=b['x_pt']-a['x_pt'];my=b['y_pt']-a['y_pt']
 assert abs(mx-(dx if owned else 0))<.005,(n,'dx',mx)
 assert abs(my-(dy if owned else 0))<.005,(n,'dy',my)
 assert abs(b['w_pt']-a['w_pt'])<.005 and abs(b['h_pt']-a['h_pt'])<.005,(n,'resized')
 if owned:result['objects'].append({'name':n,'text':a.get('text'),'dx_pt':round(mx,4),'dy_pt':round(my,4)})
Path(output).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('PASS: owned objects moved together, other objects remained, connector targets preserved')
