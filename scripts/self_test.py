#!/usr/bin/env python3
"""Run offline test cases; no provider requests."""
import json,subprocess,sys,tempfile
from PIL import Image, ImageChops
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
S=ROOT/'scripts'
def run(script,*args,code=0):
    p=subprocess.run([sys.executable,str(S/script),*(str(x) for x in args)],capture_output=True,text=True)
    assert p.returncode==code,(p.returncode,p.stderr,p.stdout)
    return json.loads(p.stdout) if p.stdout.strip() else None
with tempfile.TemporaryDirectory() as t:
    t=Path(t);f=t/'fixtures'
    run('make_fixtures.py','--out',f)
    a=f/'01-facade.png';b=f/'06-drift-control.png'
    x=run('compare_geometry.py',a,a,'--output-dir',t/'same')
    assert x['edge_f1']==1
    y=run('compare_geometry.py',a,b,'--output-dir',t/'drift','--landmarks-original',f/'01-facade.landmarks.json','--landmarks-candidate',f/'06-drift-control.landmarks.json')
    assert y['annotated_landmarks']['iou']['janela_esquerda']<.6
    assert y['edge_f1']<x['edge_f1']
    assert run('cost_guard.py','--provider','native','--confirmed-included')['allowed']
    assert not run('cost_guard.py','--provider','external','--usd-per-call','0.10','--approved','--external-transfer-approved','--budget-brl','100',code=3)['allowed']
    assert not run('cost_guard.py','--provider','free-external','--confirmed-included',code=3)['allowed']
    assert not run('cost_guard.py','--mode','professional','--provider','external','--approved','--external-transfer-approved','--budget-brl','100',code=3)['allowed']
    assert not run('cost_guard.py','--mode','professional','--provider','external','--approved','--external-transfer-approved','--usd-per-call','10','--budget-brl','5',code=3)['allowed']
    signed=t/'signed.png'; overlay=t/'overlay.png'
    subprocess.run([sys.executable,str(S/'watermark.py'),str(a),str(signed)],check=True,capture_output=True)
    subprocess.run([sys.executable,str(S/'watermark.py'),str(a),str(overlay),'--placement','overlay'],check=True,capture_output=True)
    with Image.open(a) as orig, Image.open(signed) as result, Image.open(overlay) as over:
        assert result.width==orig.width and result.height>orig.height
        assert ImageChops.difference(orig.convert('RGB'),result.crop((0,0,*orig.size)).convert('RGB')).getbbox() is None
        assert over.size==orig.size
    assert subprocess.run([sys.executable,str(S/'watermark.py'),str(a),str(a)],capture_output=True).returncode != 0
    print(json.dumps({'status':'PASS','tests':10,'identical_edge_f1':x['edge_f1'],'drift_edge_f1':y['edge_f1'],'shifted_window_iou':y['annotated_landmarks']['iou']['janela_esquerda'],'network_calls':0},indent=2))
