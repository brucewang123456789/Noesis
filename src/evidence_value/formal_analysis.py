"""Predeclared source-clustered statistics and terminal-gate counterfactuals."""
from pathlib import Path
from fractions import Fraction as F
import random,math,json,hashlib,itertools,statistics
from .formal_data import formal_rows,ROOT as DATA_ROOT
from .policy_data import reconstruct,root_outcome
from .math_policy import CompactPlanner,inds
from .core import load,dump,digest

KEYS=('utility','correct','wrong','defer','cost')
ARMS=('base','imitation','regret')

def average(xs):return sum(xs)/len(xs)
def assert_close(a,b,tol=1e-7):assert abs(a-b)<tol,(a,b)

def trajectory_ablation(p,q):
    """Same exact query continuation; remove only terminal risk gate, not acquisition."""
    solver=CompactPlanner(p)
    result={m:{k:F(0) for k in KEYS} for m in ('gated','forced_map')}
    for world in range(p.n):
        prob=p.w[world]/p.mass(p.full);s=p.full;b=3;c=F(0)
        first=True
        while True:
            if first:
                first=False
                decision=('query',q) if q is not None else p.stop(s)[1]
            else: decision=solver.value(s,b)[1]
            kind,j=decision
            if kind!='query':break
            assert b>0
            s=next(t for t in p.split(s,j) if t>>world&1);b-=1;c+=p.cost[j]
        possible=[i for i in p.candidates if s>>i&1]
        ungated=max(possible,key=lambda i:(p.w[i],-i)) if possible else None
        gated=j if kind=='commit' else None
        for m,chosen in [('gated',gated),('forced_map',ungated)]:
            v=result[m]
            v['correct']+=prob*(chosen==world)
            v['wrong']+=prob*(chosen is not None and chosen!=world)
            v['defer']+=prob*(chosen is None)
            v['cost']+=prob*c
    for m in result:
        v=result[m];v['utility']=v['correct']-p.loss*v['wrong']-v['cost']
        assert v['correct']+v['wrong']+v['defer']==1
    assert result['gated']['utility']==root_outcome(p,q)['utility']
    return result

def panel_baselines(rows):
    out={}
    for r in rows:
        p=reconstruct(r)
        by_action=[trajectory_ablation(p,q) for q in r['action_ids']]
        values=[float(v['gated']['utility']) for v in by_action]
        assert all(abs(a-float(F(b)))<1e-10 for a,b in zip(values,r['exact_q']))
        # All competitors have the same legal actions and exact future continuation.
        q2=[f[7] if q is not None else float(p.stop(p.full)[0]) for q,f in zip(r['action_ids'],r['decision_features'])]
        q1=[f[6] if q is not None else float(p.stop(p.full)[0]) for q,f in zip(r['action_ids'],r['decision_features'])]
        i2=max(range(len(q2)),key=q2.__getitem__);i1=max(range(len(q1)),key=q1.__getitem__)
        out[r['id']]=dict(action_ids=r['action_ids'],reference_outcomes=[{k:float(v) for k,v in root_outcome(p,q).items()} for q in r['action_ids']],root_outcomes=[{m:{k:float(x) for k,x in a[m].items()} for m in a} for a in by_action],
            oracle=max(values),two_step=values[i2],one_step=values[i1],uniform=average(values),stop=values[r['action_ids'].index(None)])
    return out

def statistic(values,label,nboot=10000):
    n=len(values);assert n>0
    wins=sum(x>1e-8 for x in values);losses=sum(x<-1e-8 for x in values);ties=n-wins-losses
    p=sum(math.comb(wins+losses,k) for k in range(wins,wins+losses+1))/2**(wins+losses) if wins+losses else 1.
    seed=int(hashlib.sha256(('271227:'+label).encode()).hexdigest()[:16],16)
    rng=random.Random(seed)
    boots=sorted(average(rng.choices(values,k=n)) for _ in range(nboot))
    return dict(n=n,mean=average(values),ci95=[boots[int(.025*nboot)],boots[int(.975*nboot)-1]],wins=wins,losses=losses,ties=ties,sign_p_one_sided=p)

def validate_run(folder,rows,baselines,model,seed,archived_weight_hashes=None):
    st=load(folder/'status.json')
    assert st['status']=='FORMAL_RUN_COMPLETE' and st['formal_started'] and st['matched']
    assert st['model']==model and st['seed']==seed
    protocol=load(folder/'protocol.json')
    assert protocol['formal_panel_sha256']==digest(DATA_ROOT/'supervision_formal.json')
    assert protocol['formal_study_protocol_sha256']==digest(DATA_ROOT/'protocol.json')
    token=load(folder/'token_manifest.json')
    assert len(token['train'])==54 and len(token['heldout'])==len(rows)
    assert [x['id'] for x in token['heldout']]==[r['id'] for r in rows]
    a,b=[load(folder/k/'train_status.json') for k in ('imitation','regret')]
    assert a['init']==b['init'] and a['input_sha256']==b['input_sha256']==digest(folder/'token_manifest.json')
    assert a['steps']==b['steps']==54
    for arm,t in [('imitation',a),('regret',b)]:
        assert t['end']!=t['init']
        loss=[json.loads(x) for x in (folder/arm/'loss.jsonl').read_text().splitlines()]
        assert len(loss)==54 and [x['step'] for x in loss]==list(range(1,55))
        assert all(math.isfinite(x['loss']) and math.isfinite(x['grad_norm']) for x in loss)
        # Verify weights locally, not distributed in reviewer evidence.
        for n,h in t['adapter_hashes'].items():
            path=folder/arm/'adapter'/n
            if path.is_file() or archived_weight_hashes is None:
                assert digest(path)==h
            else:
                # Explicit evidence-only replay: an excluded binary is NOT
                # asserted to exist locally; require its historical receipt.
                assert n=='adapter_model.safetensors'
                assert archived_weight_hashes[str(Path(arm)/'adapter'/n)]==h
    out={}
    for arm in ARMS:
        items=load(folder/arm/'rows.json')
        assert len(items)==len(rows)
        live=load(folder/arm/'live_audit_summary.json');raw=load(folder/arm/'live_audit_rows.json')
        assert live==st['live_audits'][arm] and live['episodes']==len(raw)
        assert live['wrong']==0 and sum(r['receipt']['status']=='REJECTED' for r in raw)==0
        assert live['verified']==sum(r['receipt']['status']=='VERIFIED' for r in raw)
        assert live['queries']==sum(len(r['observations']) for r in raw)
        results=[]
        for record,row in zip(items,rows):
            assert record['id']==row['id'] and record['action_ids']==row['action_ids']
            probs=record['probabilities'];outs=baselines[row['id']]['root_outcomes']
            assert len(probs)==len(outs) and all(0<=x<=1 for x in probs)
            assert_close(sum(probs),1.,2e-7)
            sel=record['action_ids'].index(record['selected'])
            scores=record['scores']; assert len(scores)==len(probs) and all(math.isfinite(x) for x in scores)
            assert sel==max(range(len(scores)),key=scores.__getitem__)
            exp=[math.exp(x-max(scores)) for x in scores];z=sum(exp)
            assert all(abs(p-x/z)<2e-7 for p,x in zip(probs,exp))
            gated_e={k:sum(p*v['gated'][k] for p,v in zip(probs,outs)) for k in KEYS}
            # Utility equality is exact; tie-breaking in exact DP may choose a
            # different optimal continuation, so other gated metrics are
            # compared against the original evaluator's exact root_outcome.
            actual=baselines[row['id']]['reference_outcomes']
            for k in KEYS:
                assert_close(record['expected'][k],sum(p*float(v[k]) for p,v in zip(probs,actual)),3e-7)
                assert_close(record['greedy'][k],float(actual[sel][k]),3e-7)
            assert_close(record['expected']['utility'],gated_e['utility'],3e-7)
            assert_close(record['greedy']['utility'],outs[sel]['gated']['utility'],3e-7)
            off_e={k:sum(p*v['forced_map'][k] for p,v in zip(probs,outs)) for k in KEYS}
            off_g=outs[sel]['forced_map']
            results.append(dict(id=row['id'],expected=record['expected'],greedy=record['greedy'],regret=record['regret'],
                same_path_risk_gated_expected=gated_e,same_path_risk_gated_greedy=outs[sel]['gated'],
                forced_map_expected=off_e,forced_map_greedy=off_g))
        out[arm]=results
    return out

def aggregate(root,jobs,archived_weight_hashes=None):
    protocol=load(DATA_ROOT/'protocol.json');rows=formal_rows();baselines=panel_baselines(rows)
    allruns={}
    for job in jobs:
        key=(job['model'],job['seed']);assert key not in allruns
        excluded = None if archived_weight_hashes is None else {
            n[len(job['path'])+1:]:h for n,h in archived_weight_hashes.items()
            if n.startswith(job['path']+'/')}
        allruns[key]=validate_run(Path(root)/job['path'],rows,baselines,*key,archived_weight_hashes=excluded)
    expected={(m['slug'],s) for m in protocol['models'] for s in protocol['seeds']}
    assert set(allruns)==expected
    modelgroups={m['slug']:[k for k in sorted(allruns) if k[0]==m['slug']] for m in protocol['models']}
    modelgroups['pooled']=sorted(allruns)
    report={'pairs':len(rows),'models':list(modelgroups)[:-1],'seeds':protocol['seeds'],'groups':{},'claim_scope':protocol['scope']}
    per_source={}
    for group,keys in modelgroups.items():
        arm_data={}
        for arm in ARMS:
            arm_data[arm]=[{k:{m:average([allruns[key][arm][i][k][m] for key in keys]) for m in KEYS}
                 for k in ('expected','greedy','same_path_risk_gated_expected','same_path_risk_gated_greedy','forced_map_expected','forced_map_greedy')} for i in range(len(rows))]
        metrics={arm:{mode:{k:average([x[mode][k] for x in items]) for k in KEYS}
                           for mode in ('expected','greedy','same_path_risk_gated_expected','same_path_risk_gated_greedy','forced_map_expected','forced_map_greedy')} for arm,items in arm_data.items()}
        for arm in ARMS: metrics[arm]['mean_regret']=average([average([x['regret'] for x in allruns[key][arm]]) for key in keys])
        diffs={}
        for comparator in ('base','imitation'):
            for mode in ('expected','greedy'):
                delta=[a[mode]['utility']-b[mode]['utility'] for a,b in zip(arm_data['regret'],arm_data[comparator])]
                diffs[comparator+'_'+mode]=statistic(delta,group+comparator+mode)
        harness={}
        for mode in ('expected','greedy'):
            gated='same_path_risk_gated_'+mode; off='forced_map_'+mode
            for k in ('wrong','utility','defer','correct','cost'):
                d=[x[gated][k]-x[off][k] for x in arm_data['regret']]
                harness[mode+'_'+k+'_gated_minus_forced_map']=statistic(d,group+mode+k+'terminal')
        other={}
        for baseline in ('one_step','two_step','uniform','oracle','stop'):
            values=[baselines[r['id']][baseline] for r in rows]
            other[baseline]={'mean':average(values),'regret_expected_minus_baseline':statistic([a['expected']['utility']-b for a,b in zip(arm_data['regret'],values)],group+baseline)}
        th=protocol['predeclared_thresholds'];gates={}
        for comparator in ('base','imitation'):
            e=diffs[comparator+'_expected'];g=diffs[comparator+'_greedy']
            gates[comparator+'_expected_gain']=e['mean']>=th['min_expected_gain']
            gates[comparator+'_positive_sources']=e['wins']/e['n']>th['min_positive_fraction']
            gates[comparator+'_greedy_noninferior']=g['mean']>=-th['greedy_noninferior_margin']-1e-9
            gates[comparator+'_expected_ci_lower_positive']=e['ci95'][0]>0
        gates['safe']=metrics['regret']['expected']['wrong']<=th['max_wrong']+1e-10 and metrics['regret']['greedy']['wrong']<=th['max_wrong']+1e-10
        report['groups'][group]=dict(metrics=metrics,paired_differences=diffs,heuristic_comparisons=other,terminal_risk_gate_counterfactual=harness,gates=gates)
        per_source[group]=dict(ids=[r['id'] for r in rows],arms=arm_data)
    report['confirmatory_success']=all(all(g['gates'].values()) for g in report['groups'].values())
    dump(Path(root)/'formal_summary.json',report);dump(Path(root)/'formal_per_source.json',per_source)
    dump(Path(root)/'baseline_outcomes.json',baselines)
    print('FORMAL_STATISTICAL_REPORT',report['confirmatory_success'],flush=True)
    return report
