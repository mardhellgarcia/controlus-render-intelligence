#!/usr/bin/env python3
"""Heuristic screen-space comparisons, not architectural measurements."""
import argparse,json
from pathlib import Path
from PIL import Image,ImageOps,ImageFilter,ImageDraw
import numpy as np

def edge(im):
    arr=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(.65)).filter(ImageFilter.FIND_EDGES))
    out=arr>35
    out[:4]=False;out[-4:]=False;out[:,:4]=False;out[:,-4:]=False
    return out

def expand(e,px):
    return np.asarray(Image.fromarray(e.astype('uint8')*255).filter(ImageFilter.MaxFilter(2*px+1)))>0

def ratio(n,d): return round(float(n/d),4) if d else None
def iou(a,b):
    ix=max(0,min(a[2],b[2])-max(a[0],b[0]))
    iy=max(0,min(a[3],b[3])-max(a[1],b[1]))
    inter=ix*iy
    return ratio(inter,(a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-inter)

def read_landmarks(path):
    data=json.loads(Path(path).read_text())
    for key,b in data.items():
        if len(b)!=4 or not all(isinstance(x,(int,float)) and 0<=x<=1 for x in b) or not (b[0]<b[2] and b[1]<b[3]):
            raise ValueError(f'Caixa inválida: {key}')
    return data

def main():
    p=argparse.ArgumentParser()
    p.add_argument('original');p.add_argument('candidate')
    p.add_argument('--output-dir',required=True)
    p.add_argument('--landmarks-original');p.add_argument('--landmarks-candidate')
    p.add_argument('--tolerance',type=int,default=5)
    a=p.parse_args()
    if not 1<=a.tolerance<=30: p.error('tolerância deve ser de 1 a 30')
    if bool(a.landmarks_original)!=bool(a.landmarks_candidate):p.error('forneça os dois arquivos de landmarks')
    orig=ImageOps.exif_transpose(Image.open(a.original)).convert('RGB')
    cand=ImageOps.exif_transpose(Image.open(a.candidate)).convert('RGB')
    output=Path(a.output_dir);output.mkdir(parents=True,exist_ok=True)
    panel=Image.new('RGB',(1600,500),'#f1f3f5')
    draw=ImageDraw.Draw(panel)
    for x,img,label in [(0,orig,'ORIGINAL'),(800,cand,'CANDIDATO')]:
        thumb=ImageOps.contain(img,(780,450));panel.paste(thumb,(x+(800-thumb.width)//2,35))
        draw.text((x+20,12),label,fill='#222222')
    panel.save(output/'comparison.png')
    mismatch=abs((orig.width/orig.height)/(cand.width/cand.height)-1)>.02
    r={'method':'edge overlap with tolerance; annotated IoU optional','status':'not_comparable_aspect_ratio' if mismatch else 'requires_visual_review','original_size':orig.size,'candidate_size':cand.size,'warning':'Comparação heurística. Não comprova geometria ou precisão dimensional. Verifique câmera, recorte, textura e oclusões.'}
    if not mismatch:
        size=ImageOps.contain(orig,(1024,1024)).size
        e1=edge(orig.resize(size));e2=edge(cand.resize(size))
        match1=e1&expand(e2,a.tolerance);match2=e2&expand(e1,a.tolerance)
        recall=ratio(match1.sum(),e1.sum());precision=ratio(match2.sum(),e2.sum())
        r.update(edge_recall=recall,edge_precision=precision,edge_f1=round(2*recall*precision/(recall+precision),4) if recall is not None and precision is not None and recall+precision else (0 if recall==0 and precision==0 else None))
        map=np.full((size[1],size[0],3),245,dtype=np.uint8)
        map[e1&~match1]=[205,65,65];map[e2&~match2]=[55,115,220];map[match1|match2]=[40,160,95]
        Image.fromarray(map).save(output/'edge_map.png')
        if a.landmarks_original:
            l1=read_landmarks(a.landmarks_original);l2=read_landmarks(a.landmarks_candidate)
            common=sorted(l1.keys()&l2.keys())
            r['annotated_landmarks']={'iou':{k:iou(l1[k],l2[k]) for k in common},'missing':sorted(l1.keys()-l2.keys()),'extra':sorted(l2.keys()-l1.keys())}
    (output/'report.json').write_text(json.dumps(r,indent=2,ensure_ascii=False))
    print(json.dumps(r,ensure_ascii=False))
if __name__=='__main__':main()
