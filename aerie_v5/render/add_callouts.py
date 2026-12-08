"""Add precise R-numbered labels to native CAD renders; no generated text."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, re, argparse
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'render/raw';OUT=ROOT/'references/native_presentation'
OUT.mkdir(parents=True,exist_ok=True)
SPEC=json.loads((ROOT/'docs/presentation-callouts.json').read_text(encoding='utf-8'))
parser=argparse.ArgumentParser();parser.add_argument('--asset',default='all',choices=['all','floor_1','floor_2','floor_3','exterior']);args=parser.parse_args()
FONT='C:/Windows/Fonts/segoeui.ttf';BOLD='C:/Windows/Fonts/seguisb.ttf'
def ft(n,b=False):return ImageFont.truetype(BOLD if b else FONT,n)
INK='#26343b';MUTED='#59656b';ACCENT='#426a7b'
def wrap(draw,text,font,width):
    lines=[];line=''
    for word in text.split():
        candidate=(line+' '+word).strip()
        if line and draw.textlength(candidate,font=font)>width:lines.append(line);line=word
        else:line=candidate
    if line:lines.append(line)
    return lines
POSITIONS={
 1:{'R05':(75,350),'R01':(75,800),'R08':(75,1270),'R03':(1930,520),'R06':(1930,1260)},
 2:{'R14':(75,350),'R07':(75,1050),'R11':(1930,400),'R02':(1930,1050)},
 3:{'R04':(75,800),'R16':(75,1260),'R12':(1930,360),'R10':(1930,1050)}
}

def callout(draw,xy,ids,title,detail,points):
    x,y=xy;w=385;left=x<1200
    draw.text((x,y),' / '.join(ids),font=ft(28,True),fill=ACCENT)
    yy=y+43
    for line in wrap(draw,title,ft(32,True),w):draw.text((x,yy),line,font=ft(32,True),fill=INK);yy+=41
    yy+=12
    for line in wrap(draw,detail,ft(25),w):draw.text((x,yy),line,font=ft(25),fill=MUTED);yy+=34
    edge=(x+w+15,y+64) if left else (x-18,y+64)
    for px,py in points:
        draw.line([edge,(edge[0]+(35 if left else -35),edge[1]),(px,py)],fill='#6c7a80',width=2)
        draw.ellipse([px-6,py-6,px+6,py+6],fill=INK,outline='#ffffff',width=2)

names={1:'Welcome + study',2:'Learning lab',3:'Makerspace'}
for n in [1,2,3]:
    if args.asset not in ['all',f'floor_{n}']:continue
    asset=f'floor_{n}';im=Image.open(RAW/f'{asset}.png').convert('RGB');d=ImageDraw.Draw(im)
    assert im.size==(2400,1800),'Use final-resolution renders, not previews'
    anchors=json.loads((RAW/f'{asset}_anchors.json').read_text())
    d.text((75,55),f'Floor {n}  /  {names[n]}',font=ft(58,True),fill=INK)
    d.text((78,133),'AERIE  •  Stacking treehouse',font=ft(27),fill=MUTED)
    for c in SPEC['floor_callouts']:
        if c['floor']!=n:continue
        key=c['item_ids'][0];title=c['title'].split('—',1)[-1].strip()
        # Two selected design motifs use one leader to avoid crossing the room.
        points=[anchors[key]]
        callout(d,POSITIONS[n][c['requirements'][0]],c['requirements'],title,c['detail'],points)
    d.text((78,1738),'CAD cutaway · Walls clipped for visibility · Small props illustrative · Printed table heights fixed',font=ft(22),fill=MUTED)
    im.save(OUT/f'{asset}.png')

if args.asset in ['all','exterior']:
    im=Image.open(RAW/'exterior.png').convert('RGB');d=ImageDraw.Draw(im)
    assert im.size==(2400,1800),'Use final-resolution renders, not previews'
    a=json.loads((RAW/'exterior_anchors.json').read_text())
    d.text((75,55),'AERIE  /  Stacking treehouse',font=ft(58,True),fill=INK)
    d.text((78,133),'Three floors  •  Lift to every level  •  11 removable pieces',font=ft(27),fill=MUTED)
    callout(d,(75,470),['R04 / R16'],'Clear lift travel','Tall guide tower; no bar across the passenger space',[a['elevator']])
    callout(d,(1930,720),['ASSEMBLY'],'Bento-style rooms','Floor and walls print together; each room lifts off',[a['tray']])
    callout(d,(75,1250),['STRUCTURE'],'Hollow stump base','Bark texture with integral locating pegs',[a['stump']])
    callout(d,(1930,300),['EXTERIOR'],'Airfoil canopy','Thicker curved shell and triangular panel seams',[a['roof']])
    d.text((78,1738),'173 × 246.5 × 405.3 mm assembled · Largest printed part axis 174 mm · Manual elevator',font=ft(22),fill=MUTED)
    im.save(OUT/'exterior.png')
print('Presentation labels written:',args.asset)
