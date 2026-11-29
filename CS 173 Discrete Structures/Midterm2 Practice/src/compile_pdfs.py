from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os
import subprocess

root=Path(__file__).resolve().parents[1]
env=os.environ.copy()
env.update(TEXMF='{'+str(root/'tmp/texmf-var')+',/usr/share/texlive/texmf-dist,/usr/share/texmf}',
           TEXMFVAR=str(root/'tmp/texmf-var'),TEXMFCONFIG=str(root/'tmp/texmf-config'),
           TEXMFCACHE=str(root/'tmp/texmf-cache'),
           TEXFORMATS=str(root/'tmp/texmf-var/web2c')+'//:')
names=['CS173_Midterm2_Questions','CS173_Midterm2_Worked_Solutions','CS173_Midterm2_Six_Practice_Exams']
def compile_one(name):
    work=root/'tmp/typeset'/name
    work.mkdir(parents=True,exist_ok=True)
    tex=work/(name+'.tex')
    cmd=['pandoc',str(root/'output'/(name+'.md')),'--from=markdown+tex_math_dollars+raw_tex','--to=latex','--standalone','--lua-filter='+str(root/'tmp/keep_mc.lua'),'--template='+str(root/'tmp/template.tex'),'-o',str(tex)]
    r=subprocess.run(cmd,capture_output=True,text=True,env=env)
    if r.returncode: return {'name':name,'stage':'pandoc','error':r.stderr}
    for pass_no in range(2):
        r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',str(tex)],cwd=work,capture_output=True,text=True,env=env)
        (work/f'build-{pass_no}.txt').write_text(r.stdout+r.stderr)
        if r.returncode:return {'name':name,'stage':'latex','pass':pass_no,'error':(r.stdout+r.stderr)[-3500:]}
    out=root/'output'/(name+'.pdf')
    out.write_bytes((work/(name+'.pdf')).read_bytes())
    return {'name':name,'bytes':out.stat().st_size}
with ThreadPoolExecutor(max_workers=3) as pool:
    for result in pool.map(compile_one,names):print(result,flush=True)
