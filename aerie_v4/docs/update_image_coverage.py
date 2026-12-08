from pathlib import Path
import json
base=Path(__file__).parent
data=json.loads((base/'requirements.json').read_text(encoding='utf-8'))
mapping={r['id']:r for r in data['requirements']}
p=base/'requirements-matrix.md';lines=p.read_text(encoding='utf-8').splitlines();out=[]
for line in lines:
    if line.startswith('| ID |'):
        line=line.replace('Close-up image','Presentation image coverage')
    if line.startswith('| R'):
        cells=line.split('|');rid=cells[1].strip();r=mapping[rid]
        cells[-2]=' ['+r['image_filename']+'](../'+r['primary_image']+')'+('; [exterior](../'+r['supporting_image']+')' if r['supporting_image'] else '')+' '
        line='|'.join(cells)
    out.append(line)
text='\n'.join(out)+'\n'
text=text.replace('Only three selected supplemental detail images are included; there is no one-image-per-requirement plan.','The four-image set contains one exterior and three floor overviews; no separate close-up images are included.')
if '## Presentation asset limit' in text:
    text=text.split('## Presentation asset limit')[0].rstrip()+'\n'
text+='\n## Presentation asset limit\n\nThe final presentation set is exactly four assets: [exterior](../presentation/exterior.png), [floor 1](../presentation/floor_1.png), [floor 2](../presentation/floor_2.png), and [floor 3](../presentation/floor_3.png). The three floor overviews and this matrix cover all 18 requirements through their shared spatial motifs and program callouts. The exterior communicates the three-story structure and elevator serving every floor. There are no separate close-ups, and exploratory alternatives are excluded from the final presentation set. The user will assemble their own slides; no deck is included.\n'
p.write_text(text,encoding='utf-8')
