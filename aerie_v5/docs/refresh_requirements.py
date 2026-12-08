"""Refresh shared requirement anchors from the authoritative v5 layout."""
from pathlib import Path
import json

root=Path(__file__).resolve().parents[1]
path=root/'docs/requirements.json'
data=json.loads(path.read_text(encoding='utf-8'))
layout_path=root/'interiors/layout.json'
layout=json.loads(layout_path.read_text(encoding='utf-8'))
items={item['id']:{**item,'floor':floor['id']} for floor in layout['floors'] for item in floor['items']}
for row in data['requirements']:
    row['canonical_items']=[{key:items[identifier][key] for key in ['id','name','bounds','height','front'] if key in items[identifier]} for identifier in row['canonical_item_ids']]
    row['floor']=items[row['canonical_item_ids'][0]]['floor']
    row['image_filename']=f"floor_{row['floor']}.png"
    row['primary_image']='presentation/'+row['image_filename']
data['version']='AERIE V'
data['layout_source']='interiors/layout.json'
data['geometry_status']='Canonical anchors refreshed from v5 layout; validation is reported separately.'
data['printed_furniture']='Fixed-height connected T-leg desk supports; conceptual full-size adjustment is a design goal, not a printed mechanism.'
data['table_construction']=layout['table_construction']
path.write_text(json.dumps(data,indent=2),encoding='utf-8')
assert len(data['requirements'])==18
print('Refreshed all 18 requirements from v5 layout')
