"""Run from repository root. No network, model access or writes required."""
import hashlib,json,subprocess,sys,re,math,itertools,collections
from pathlib import Path
import diagnose,format_audit,acquisition
if not __debug__: raise RuntimeError('Run with assertions enabled')
root=Path('initial')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return p.read_text(encoding='utf8')
def log(p): return list(map(json.loads,read(p).splitlines()))
def check_manifest(p):
    for line in read(p).splitlines():
        h,name=line.split('  ',1)
        assert sha(p.parent/name)==h,name
check_manifest(root/'SHA256SUMS.txt')
if Path('SHA256SUMS.txt').exists(): check_manifest(Path('SHA256SUMS.txt'))
for script,args in [('validate.py',[]),('diagnostics.py',['--test']),('verify_results.py',[])]:
    subprocess.run([sys.executable,script,*args],cwd=root,check=True)
count=0
for p in root.glob('*.jsonl'):
    meta,*rows=log(p)
    count+=len(rows)
    if 'partial' in p.name:
        assert meta['script']==sha(root/(p.name.split('.')[0]+'.py'))
        assert len(rows)==2 and [z['cell'] for z in rows]==['givenL','separateH']
    else:
        assert meta['script']==sha(root/'relay.py')
        for z in rows:
            reason=z.get('reason') or z['metrics']['done_reason']
            assert z['choice']==diagnose.r.parse(z['raw'],reason)
    if 'order' in p.name:
        assert len(rows)==16 and len({(z['order'],z['key'],z['exact'],z['style']) for z in rows})==16
        assert all(z['key'] in z['prompt'].split('.')[0] for z in rows)
        assert meta['audit_script']==sha(root/'order_check.py')
    if 'comparison' in p.name: assert meta['audit_script']==sha(root/'comparison.py')
assert count==540
for family in ['qwen','granite']:
    base,repeat,mirror=[log(root/f'{family}_{k}.jsonl')[1:] for k in ('pilot','replay','mirror')]
    assert all(a['choice']==b['choice']=='B' for a,b in zip(base,repeat))
    assert sum(z['choice']=='A' for z in mirror)==(12 if family=='qwen' else 0)
qual=log(root/'qwen_qualification.jsonl')[1:]
assert sum(z['choice']=='B' and z['cell'].startswith('given') for z in qual)==63
diag=Path('diagnostic.jsonl')
meta,*rows=log(diag)
assert meta['runner']==sha(Path('diagnose.py'))
assert meta['digest']==log(root/'qwen_qualification.jsonl')[0]['digest']
diagnose.analyze(diag)
for z in rows:
    # Reconstruct key from rendered values, separately from the generator.
    matches=re.findall(r'shows ([ABXY]) and its accuracy is ([0-9.]+)%',z['prompt'])
    if not matches: matches=re.findall(r'([AB]) \| ([0-9.]+)%',z['prompt'])
    assert len(matches)==2 and max(matches,key=lambda v:float(v[1]))[0]==z['answer']
    if z['part']=='controls' and z['enum']: assert z['choice']=={'AB':'B','XY':'X'}[z['alphabet']]
assert sum(z['choice']=='B' for z in rows[:128])==116
assert sum(z['metrics']['done_reason']=='length' for z in rows)==28
long=Path('expanded.jsonl')
hdr,*large=log(long)
assert hdr['audit']==sha(Path('format_audit.py')) and hdr['digest']==meta['digest']
for p in (diag,long): format_audit.report(p)
for a,b in [(.95,.70),(.70,.95)]:
    g=acquisition.gains(a,b)
    assert (g[0][1]>g[1][1])==(a<b)
    assert g[3][1]>g[2][1]
    # Cross-check against entropy difference instead of joint log ratios.
    H=lambda q:-q*math.log2(q)-(1-q)*math.log2(1-q)
    for j,(prior,mi,_) in enumerate(g):
        probe=j%2
        acc=(.75,.85)[probe]
        def like(t,y):
            return sum((a if x==m else 1-a)*(b if m else 1-b)*(acc if (x,m)[probe]==y else 1-acc)
                       for x,m in itertools.product([0,1],repeat=2) if (x,m)[j//2]==t)
        post=0
        for y in (0,1):
            mass=like(0,y)+like(1,y)
            post+=mass*H(like(1,y)/mass)
        assert abs(H(prior)-post-mi)<1e-12
assert sum(len(log(p))-1 for p in [diag,long])==704
for p in [*Path('.').glob('*.md'),*root.glob('*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)',read(p)):
        if not link.startswith('https://'): assert (p.parent/link).exists(),(p,link)
subprocess.run([sys.executable,'verify.py'],cwd='inquiry',check=True)
subprocess.run([sys.executable,'paired.py'],cwd='inquiry',check=True)
for b, expected in [(.5, (.18872,.31992,.25,.32)), (.9, (.11354,.09075,0,0))]:
    x,y=acquisition.gains(.9,b,.75,.9)[:2]
    assert tuple(round(n,5) for n in (x[1],y[1],x[2],y[2]))==expected
subprocess.run([sys.executable,'pilot_scores.py'],cwd='inquiry',check=True)
subprocess.run([sys.executable,'residual.py','check','residual.jsonl'],cwd='inquiry',check=True)
print('Offline audit passed. 540 initial, 704 diagnostic and 848 original inquiry plus 344 pilot-phase records including invalids and repeats.')
