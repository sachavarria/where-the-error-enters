"""Post hoc positive control: give the two gains within the task itself."""
import interface as ui, study,sys
def plan():
    for z in study.design():
        if z['optimal'] is None: continue
        units='bits' if z['metric']==1 else 'probability units'
        prompt=z['prompt'].splitlines()
        for j in [1,2]:
            idx=z['labels'].index(prompt[j].split(':')[0])
            prompt[j]+=f". Calculated expected gain: {z['values'][idx]:.5f} {units}."
        prompt.insert(3,'Choose the instrument with the larger calculated expected gain.')
        yield dict(**{k:z[k] for k in ['i','metric','flip','row','menu','family']},
                   prompt='\n'.join(prompt),key=z['labels'][z['optimal']])
if __name__=='__main__':
    rows=list(plan())
    if sys.argv[1]=='collect': ui.collect(sys.argv[2],rows,'posthoc supplied gains')
    data=ui.check(sys.argv[2],rows)
    for field in ['metric','key','row','menu','family']:
        for val in sorted(set(z[field] for z in data)):
            g=[z for z in data if z[field]==val]
            print(field,val,sum(z['strict']==z['key'] for z in g),len(g))
    print('invalid',sum(z['strict']=='?' for z in data))
