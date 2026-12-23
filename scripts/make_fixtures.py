#!/usr/bin/env python3
"""Draw original, synthetic architectural diagrams. No AI, no external images."""
import argparse,json
from pathlib import Path
from PIL import Image,ImageDraw

W,H=1200,760
def canvas(bg='#f4f5f2'):
    return Image.new('RGB',(W,H),bg)
def norm(b): return [round(v/d,6) for v,d in zip(b,(W,H,W,H))]
def facade(mode='clay', drift=False):
    im=canvas('#e4edf0' if mode=='material' else '#f7f7f5');d=ImageDraw.Draw(im)
    line='#444b50' if mode!='sketch' else '#3a3f41'
    wall='#c7c3b6' if mode=='material' else '#dddeda' if mode=='clay' else '#f7f7f5'
    glass='#435b64' if mode=='material' else '#a7b4b9' if mode=='clay' else '#f7f7f5'
    d.rectangle((0,610,W,H),fill='#99a68c' if mode=='material' else '#e8e9e6')
    d.rectangle((115,293,1085,610),fill=wall,outline=line,width=4)
    d.rectangle((92,270,1108,304),fill='#969a96' if mode!='sketch' else '#f7f7f5',outline=line,width=4)
    d.rectangle((250,177,735,270),fill=wall,outline=line,width=4)
    d.rectangle((232,155,753,184),fill='#8b918f' if mode!='sketch' else '#f7f7f5',outline=line,width=4)
    b={'janela_superior':(323,194,575,252),'janela_esquerda':(165+(90 if drift else 0),355,415+(90 if drift else 0),515),'porta':(496,345,632,610),'janela_direita':(790,345,1035,515)}
    for k,box in b.items():
        d.rectangle(box,fill=glass if k!='porta' else ('#785c43' if mode=='material' else wall),outline=line,width=5)
        x1,y1,x2,y2=box
        if k!='porta': d.line(((x1+x2)//2,y1,(x1+x2)//2,y2),fill=line,width=3)
        else:d.ellipse((x2-23,475,x2-15,483),fill=line)
    d.line((90,610,1110,610),fill=line,width=4)
    if mode=='sketch':
        for x in range(118,1084,20):
            d.line((x,306,x+12,318),fill='#bbbbbb',width=1)
    if mode=='material':
        for y in range(372,610,23):d.line((501,y,627,y),fill='#624a37',width=2)
    b['volume_inferior']=(115,293,1085,610);b['volume_superior']=(250,177,735,270)
    return im,{k:norm(v) for k,v in b.items()}

def interior():
    im=canvas();d=ImageDraw.Draw(im)
    d.polygon([(0,0),(1200,0),(900,140),(300,140)],fill='#f0efeb',outline='#666666',width=3)
    d.polygon([(0,0),(300,140),(300,555),(0,760)],fill='#dfdfd9',outline='#626562',width=3)
    d.polygon([(900,140),(1200,0),(1200,760),(900,555)],fill='#deddd7',outline='#666666',width=3)
    d.rectangle((300,140,900,555),fill='#f1f0eb',outline='#666666',width=3)
    d.polygon([(0,760),(300,555),(900,555),(1200,760)],fill='#c1bbae',outline='#666666',width=3)
    d.rectangle((390,210,650,413),fill='#a6c3d1',outline='#60696d',width=6)
    d.line((520,210,520,413),fill='#60696d',width=4)
    d.rectangle((734,235,848,555),fill='#c7b8a3',outline='#666666',width=5)
    d.polygon([(345,470),(428,430),(687,430),(760,470),(760,550),(345,550)],fill='#c9cbc5',outline='#666666',width=4)
    d.rectangle((345,468,760,550),fill='#b6bbb4',outline='#666666',width=4)
    d.ellipse((510,575,815,640),fill='#a29480',outline='#666666',width=3)
    d.line((550,630,550,677),fill='#666666',width=5);d.line((780,630,780,677),fill='#666666',width=5)
    return im

def floorplan():
    im=canvas('#fafaf9');d=ImageDraw.Draw(im)
    # Walls interrupted at actual openings.
    walls=[(160,110,1040,130),(160,630,1040,650),(160,110,180,650),(1020,110,1040,650),
           (560,130,580,300),(560,380,580,630),(180,390,370,410),(450,390,560,410),
           (580,335,780,355),(860,335,1020,355)]
    for b in walls:d.rectangle(b,fill='#40454b')
    # Sheets represent conceptual zoning, not dimensions.
    for b,color,label in [((185,135,555,385),'#e3e8dd','SALA'),((185,415,555,625),'#e9e3d8','COZINHA'),((585,135,1015,330),'#dce5ec','QUARTO'),((585,360,1015,625),'#e9e2e5','ESCRITORIO')]:
        d.rectangle(b,fill=color);d.text((b[0]+14,b[1]+14),label,fill='#38424a')
    for b in [(230,205,490,280),(240,470,470,530),(680,170,910,280),(720,445,960,500)]:
        d.rounded_rectangle(b,radius=8,fill='#c2c1b7',outline='#626562',width=3)
    for x,y in [(370,390),(560,300),(780,335)]:
        d.arc((x-40,y-40,x+120,y+120),0,90,fill='#757575',width=2)
    return im

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',required=True);a=p.parse_args()
    out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    records=[]
    def save(id,im,task,landmarks=None):
        filename=id+'.png';im.save(out/filename,optimize=True)
        row={'id':id,'file':filename,'task':task,'synthetic':True}
        if landmarks:
            path=id+'.landmarks.json';(out/path).write_text(json.dumps(landmarks,indent=2));row['landmarks']=path
        records.append(row)
    for mode,id,task,drift in [('clay','01-facade','Render exterior, manter todos os vãos',False),('sketch','02-sketch','Croqui para render, manter composição',False),('material','05-material-control','Controle esquemático, geometria igual',False),('clay','06-drift-control','Controle negativo: janela esquerda deslocada',True)]:
        im,l=facade(mode,drift);save(id,im,task,l)
    save('03-interior',interior(),'Render interior, preservar parede, janela, porta e câmera')
    save('04-floorplan',floorplan(),'Humanizar planta 2D sem mover paredes')
    (out/'manifest.json').write_text(json.dumps({'origin':'Desenhos sintéticos originais gerados por script; nenhum dado real, escala não executiva, não são renders IA','cases':sorted(records,key=lambda r:r['id'])},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
