from pathlib import Path
import sys,zipfile,re,json,hashlib
from xml.etree import ElementTree as E

source=Path(sys.argv[1]);out=Path(sys.argv[2])
A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
P='{http://schemas.openxmlformats.org/presentationml/2006/main}'
report={'source_name':source.name,'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'slides':[]}
with zipfile.ZipFile(source) as z:
    names=sorted((n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)),key=lambda n:int(re.search(r'(\d+)\.xml',n).group(1)))
    for name in names:
        root=E.fromstring(z.read(name))
        texts=[x.text or '' for x in root.iter(A+'t')]
        rec={'slide':int(re.search(r'(\d+)\.xml',name).group(1)),'text':texts,'fonts':sorted({x.get('typeface') for tag in ['latin','ea','cs'] for x in root.iter(A+tag)}),'explicit_sizes_pt':sorted({int(x.get('sz'))/100 for x in root.iter() if x.get('sz')}),'tables':len(list(root.iter(A+'tbl'))),'shadows':len(list(root.iter(A+'outerShdw')))+len(list(root.iter(A+'innerShdw'))),'connectors':[]}
        for c in root.iter(P+'cxnSp'):
            nv=c.find('.//'+P+'cNvPr');start=c.find('.//'+A+'stCxn');end=c.find('.//'+A+'endCxn');geom=c.find('.//'+A+'prstGeom')
            rec['connectors'].append({'name':nv.get('name'),'start':dict(start.attrib) if start is not None else None,'end':dict(end.attrib) if end is not None else None,'geometry':geom.get('prst') if geom is not None else None})
        report['slides'].append(rec)
    report['notes_count']=len([n for n in z.namelist() if re.fullmatch(r'ppt/notesSlides/notesSlide\d+\.xml',n)])
    report['macro_project']=any('vbaproject' in n.lower() for n in z.namelist())
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:v for k,v in report.items() if k!='slides'},ensure_ascii=False))
for s in report['slides']:print(json.dumps({k:v for k,v in s.items() if k!='text'},ensure_ascii=False))
