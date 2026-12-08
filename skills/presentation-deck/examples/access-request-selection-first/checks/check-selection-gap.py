"""Read final top-level OOXML rectangles; never edit the presentation.
Usage: script pptx inventory.json slide title-name output.json [work-name ...]
Inventory is from inspect_group_motion.py (group transforms resolved).
"""
import sys,json,zipfile,itertools
from pathlib import Path
from xml.etree import ElementTree as E
pptx,inv,slide,title,out,*work_names=sys.argv[1:]
rows=json.loads(Path(inv).read_text(encoding='utf8'))[slide]
with zipfile.ZipFile(pptx) as z:
    size=E.fromstring(z.read('ppt/presentation.xml')).find('{http://schemas.openxmlformats.org/presentationml/2006/main}sldSz')
scale=int(size.get('cx'))/12700/960
top=[r for r in rows if not r['parents']]
t=next(r for r in top if r['name']==title)
groups=[r for r in top if r['name'] in work_names] if work_names else [r for r in top if r['type']=='grpSp']
assert groups,'No top-level work units'
if work_names: assert {r['name'] for r in groups}==set(work_names),'Missing work unit'
checks=[]
for a,b,required in [(t,g,30*scale) for g in groups]+[(a,b,24*scale) for a,b in itertools.combinations(groups,2)]:
    dx=max(a['x_pt']-(b['x_pt']+b['w_pt']),b['x_pt']-(a['x_pt']+a['w_pt']),0)
    dy=max(a['y_pt']-(b['y_pt']+b['h_pt']),b['y_pt']-(a['y_pt']+a['h_pt']),0)
    gap=max(dx,dy)
    checks.append({'a':a['name'],'b':b['name'],'horizontal_gap_pt':round(dx,4),'vertical_gap_pt':round(dy,4),'required_gap_pt':round(required,4),'pass':gap+.005>=required})
report={'source':Path(pptx).name,'slide':int(slide),'scale_to_960pt':scale,'metric':'horizontal OR vertical rectangle separation','rectangles':[{k:r[k] for k in ['name','x_pt','y_pt','w_pt','h_pt']} for r in [t]+groups],'checks':checks,'pass':all(c['pass'] for c in checks),'scope':'Named title and specified top-level work units (or all top-level groups by default); single shapes may contain role and task text. Rotation must be rejected by inventory helper. Mouse selection is a separate test.'}
Path(out).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'pass':report['pass'],'checks':len(checks),'failed':[c for c in checks if not c['pass']]},ensure_ascii=False))
