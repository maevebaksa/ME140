"""Render the actual revised assembly; no generated geometry or textures."""
from pathlib import Path
import importlib.util
import trimesh as tm
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/'model/furnished/AERIE_V_furnished.glb'
targets=[ROOT/'references/exterior_geometry.png',ROOT/'references/exterior_top_geometry.png']
if all(p.exists() and p.stat().st_mtime>source.stat().st_mtime for p in targets):
    print('Exterior geometry references already current.');raise SystemExit(0)
spec=importlib.util.spec_from_file_location('interiors',ROOT/'interiors/build_interiors.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
s=tm.load(ROOT/'model/furnished/AERIE_V_furnished.glb',force='scene')
mod.render(s,ROOT/'references/exterior_geometry.png',(0,-30,205),scale=2.7,W=1200,H=1500,azimuth=-55,elevation=25)
mod.render(s,ROOT/'references/exterior_top_geometry.png',(0,-25,205),scale=3.4,W=1200,H=1500,azimuth=-72,elevation=55)
