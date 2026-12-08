import argparse,json,re,zipfile
from pathlib import Path
import xml.etree.ElementTree as E

A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
P='{http://schemas.openxmlformats.org/presentationml/2006/main}'
parser=argparse.ArgumentParser()
parser.add_argument('pptx',type=Path)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()

def inventory(root):
    objects=[]
    def walk(container,tx=0,ty=0,sx=1,sy=1,parents=()):
        for node in container:
            if node.tag not in [P+'sp',P+'grpSp',P+'cxnSp',P+'graphicFrame',P+'pic']:continue
            nv=node.find('.//'+P+'cNvPr')
            name=nv.get('name','');ident=nv.get('id')
            isgroup=node.tag==P+'grpSp'
            if isgroup:xf=node.find(P+'grpSpPr/'+A+'xfrm')
            elif node.tag==P+'graphicFrame':xf=node.find(P+'xfrm')
            else:xf=node.find(P+'spPr/'+A+'xfrm')
            rec={'id':ident,'name':name,'type':node.tag.rsplit('}',1)[1],'parents':list(parents)}
            off=ext=None
            if xf is not None:
                if xf.get('rot','0')!='0':
                    if node.tag!=P+'cxnSp':raise ValueError('Rotated non-connector requires additional transformation: '+name)
                    rec['connector_rotation_degrees']=int(xf.get('rot'))/60000
                    rec['connector_bounds_are_pre_rotation']=True
                off=xf.find(A+'off');ext=xf.find(A+'ext')
                if off is not None and ext is not None:
                    x,y=int(off.get('x')),int(off.get('y'));w,h=int(ext.get('cx')),int(ext.get('cy'))
                    rec.update(x_pt=round((tx+sx*x)/12700,4),y_pt=round((ty+sy*y)/12700,4),w_pt=round(sx*w/12700,4),h_pt=round(sy*h/12700,4))
            if not isgroup:
                rec['text']=''.join(t.text or '' for t in node.iter(A+'t'))
                rec['fonts']=sorted({e.get('typeface') for tag in ['latin','ea','cs'] for e in node.iter(A+tag)})
                rec['sizes_pt']=sorted({int(e.get('sz'))/100 for e in node.iter() if e.get('sz')})
            if node.tag==P+'cxnSp':
                start,end=node.find('.//'+A+'stCxn'),node.find('.//'+A+'endCxn')
                rec['start']=dict(start.attrib) if start is not None else None
                rec['end']=dict(end.attrib) if end is not None else None
            objects.append(rec)
            if isgroup:
                chOff=xf.find(A+'chOff');chExt=xf.find(A+'chExt')
                nsx=sx*int(ext.get('cx'))/int(chExt.get('cx'))
                nsy=sy*int(ext.get('cy'))/int(chExt.get('cy'))
                ntx=tx+sx*int(off.get('x'))-nsx*int(chOff.get('x'))
                nty=ty+sy*int(off.get('y'))-nsy*int(chOff.get('y'))
                walk(node,ntx,nty,nsx,nsy,parents+(name,))
    walk(root.find(P+'cSld/'+P+'spTree'))
    return objects

with zipfile.ZipFile(args.pptx) as z:
    names=sorted((n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)),key=lambda n:int(re.search(r'(\d+)\.xml',n).group(1)))
    report={str(i+1):inventory(E.fromstring(z.read(n))) for i,n in enumerate(names)}
args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Slides inspected:',len(report))
