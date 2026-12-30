#!/usr/bin/env python3
"""Recompute manuscript tables 3–8 and export underlying figure data.

Published cells are transcribed from the supplied 16-page manuscript.
Each archived input retains its original bytes in results/.
"""
import argparse,csv,json,math,statistics,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; R=ROOT/'results/formal'; C=ROOT/'results/cpu'
load=lambda p:json.loads(p.read_text())
MODELS=['olmo-hybrid-7b','qwen25-coder-7b','pooled']; ARMS=['base','imitation','regret']
def verify(output=None):
    count=0; tables={}
    def row(name,actual,expected,places):
        nonlocal count
        assert len(actual)==len(expected)==len(places)
        for i,(a,b,n) in enumerate(zip(actual,expected,places)):
            if n is None: assert a==b,(name,i,a,b)
            else: assert f'{a:.{n}f}'==f'{float(b):.{n}f}',(name,i,a,b)
            count+=1
    def put(name,headers,rows):
        tables[name]=(headers,rows)
    summary=load(R/'formal_summary.json'); groups=summary['groups']; jobs=load(R/'completed_jobs.json')
    assert summary['confirmatory_success'] and summary['pairs']==64 and summary['seeds']==[17,29,43]
    source=load(R/'formal_source_manifest.json')
    assert (source['candidate_count'],source['eligible_sources'],source['pairs'],source['exact_actions'])==(474,128,64,1116)
    assert len(source['excluded_prior_source_ids'])==427 and len(source['excluded_prior_fingerprints'])==399
    assert len(source['processed_source_ids'])==256 and len(source['unconstructable_source_ids'])==113
    table3=[
      [.1064,.1111,34.81,.2417,.1687,37.57,.2070],[.1137,.1038,36.86,.2549,.1715,39.91,.2276],[.1582,.0594,37.63,.2181,.1717,37.54,.2037],
      [.1074,.1101,35.55,.2481,.1311,34.28,.2117],[.1090,.1085,35.80,.2490,.1411,35.92,.2182],[.1354,.0821,38.43,.2489,.1659,38.43,.2184],
      [.1069,.1106,35.18,.2449,.1499,35.93,.2094],[.1113,.1062,36.33,.2520,.1563,37.92,.2229],[.1468,.0707,38.03,.2335,.1688,37.98,.2110]]
    rows=[]
    for model in MODELS:
        for arm in ARMS:
            m=groups[model]['metrics'][arm]; e=m['expected'];g=m['greedy']
            assert e['wrong']==g['wrong']==0
            v=[e['utility'],m['mean_regret'],100*e['correct'],e['cost'],g['utility'],100*g['correct'],g['cost']]
            row('table3/'+model+'/'+arm,v,table3[len(rows)],[4,4,2,4,4,2,4]);rows.append([model,arm,*v])
    put('table3',['model','arm','expected_utility','regret','expected_correct_pct','expected_cost','greedy_utility','greedy_correct_pct','greedy_cost'],rows)
    t4=[
      [0,.1468,.1145,.1792,52,0,12],[.1022,.0445,.0365,.0531,61,0,3],[0,.1468,.1148,.1789,52,0,12],[.1664,-.0196,-.0278,-.0110,14,0,50],[.2175,-.0707,-.0799,-.0619,0,0,64]]
    rows=[]
    for k,target in zip(['stop','uniform','one_step','two_step','oracle'],t4):
        a=groups['pooled']['heuristic_comparisons'][k];d=a['regret_expected_minus_baseline']
        v=[a['mean'],d['mean'],*d['ci95'],d['wins'],d['ties'],d['losses']]
        row('table4/'+k,v,target,[4,4,4,4,None,None,None]);rows.append([k,*v])
    put('table4',['policy','utility','difference','lo95','hi95','wins','ties','losses'],rows)
    t5=[[432,240,0,192,1101],[432,250,0,182,1110],[432,258,0,174,1042],
        [432,258,0,174,1137],[432,251,0,181,1123],[432,258,0,174,1042],
        [864,498,0,366,2238],[864,501,0,363,2233],[864,516,0,348,2084]]
    t6=[[4.69,None,193.04,33.80,14.11,14.51],[4.42,1603.62,194.07,34.75,16.45,16.89],[4.42,1611.13,191.66,34.15,16.45,16.87],
        [3.47,None,61.15,36.65,14.38,14.57],[3.03,190.13,63.16,35.71,16.21,16.93],[3.03,189.91,63.29,33.82,16.20,16.93]]
    rows5=[];rows6=[]
    timing_all=[]
    for model in MODELS:
        for arm in ARMS:
            paths=[R/j['path']/arm for j in jobs if model=='pooled' or j['model']==model]
            live=[load(p/'live_audit_summary.json') for p in paths]
            ep,verified,wrong,queries=(sum(a[k] for a in live) for k in ('episodes','verified','wrong','queries'))
            v=[ep,verified,wrong,ep-verified-wrong,queries]
            row('table5/'+model+'/'+arm,v,t5[len(rows5)],[None]*5);rows5.append([model,arm,*v])
            if model=='pooled':continue
            t=[load(p/'timing.json') for p in paths];timing_all.extend(t)
            v=[statistics.mean(x['load_seconds'] for x in t),None if arm=='base' else statistics.mean(x['train_seconds'] for x in t),statistics.mean(x['eval_seconds'] for x in t),statistics.mean(x['live_audit_seconds'] for x in t),max(x['peak_allocated_bytes'] for x in t)/2**30,max(x['peak_reserved_bytes'] for x in t)/2**30]
            row('table6/'+model+'/'+arm,v,t6[len(rows6)],[2,None if arm=='base' else 2,2,2,2,2]);rows6.append([model,arm,*v])
    put('table5',['model','arm','trajectories','verified','wrong','deferred','queries'],rows5)
    put('table6',['model','arm','load_s','train_s','eval_s','audit_s','allocated_gib','reserved_gib'],rows6)
    t7=[[.1064,.1112,.1646,.1687,.1690,.1683,.1111,.1063,.0529],[.1064,.1146,.1543,.1687,.1710,.1745,.1111,.1030,.0632],[.1064,.1153,.1555,.1687,.1746,.1724,.1111,.1022,.0620],
        [.1074,.1084,.1405,.1311,.1370,.1684,.1101,.1092,.0770],[.1074,.1089,.1324,.1311,.1435,.1663,.1101,.1086,.0851],[.1074,.1097,.1333,.1311,.1428,.1628,.1101,.1078,.0842]]
    rows=[];losses=[]
    for j,target in zip(sorted(jobs,key=lambda j:(j['model'],j['seed'])),t7):
        p=R/j['path'];m=load(p/'status.json')['metrics']
        v=[m[a]['expected']['utility'] for a in ARMS]+[m[a]['greedy']['utility'] for a in ARMS]+[m[a]['mean_regret'] for a in ARMS]
        row('table7/'+j['path'],v,target,[4]*9);rows.append([j['model'],j['seed'],*v])
        for arm in ('imitation','regret'):
            l=[json.loads(x) for x in (p/arm/'loss.jsonl').read_text().splitlines()]
            assert len(l)==54 and [x['step'] for x in l]==list(range(1,55))
            for x in l:
                assert all(math.isfinite(x[k]) for k in ('loss','expected_regret','grad_norm'))
                losses.append([j['model'],j['seed'],arm,x['step'],x['epoch'],x['expected_regret'],x['grad_norm'],x['loss']])
    assert len(losses)==648
    put('table7',['model','seed','expected_base','expected_imitation','expected_regret','greedy_base','greedy_imitation','greedy_regret','regret_base','regret_imitation','regret_regret'],rows)
    put('figure7',['model','seed','arm','step','epoch','expected_regret','grad_norm','loss'],losses)
    t8=[[145,.6422,.6029,.6397,.6246,.6260,.6227,.6411],[48,.6065,.5617,.6016,.5926,.5916,.5891,.6037],[48,.5949,.5560,.5889,.5545,.5536,.5613,.5949],[48,.6442,.5940,.6418,.6373,.6368,.6340,.6411],[48,.5311,.4970,.5212,.5032,.5013,.4992,.5289],
        [48,.6065,.5617,.6016,.5849,.5849,.5285,.6037],[48,.5759,.5173,.5649,.4595,.4595,.5004,.5731],[48,.5544,.4429,.5354,.4431,.4443,.5498],[48,.5185,.3676,.4986,.4104,.4104,.3320,.5126],[24,.2064,0,-.0137,-.1057,-.1206,-.1537,.1980]]
    # The row for cost ratio 4 has seven utility cells, including fixed.
    t8[7]=[48,.5544,.4429,.5354,.4431,.4431,.4443,.5498]
    base=load(C/'results.json');fidelity=load(C/'fidelity_results.json');factor=load(C/'factor_results.json')
    configurations=[(k,base[k]) for k in ('development','heldout','heldout-budget2-cost1','heldout-budget3-cost1/2','heldout-budget3-cost2')]+[('fidelity-'+k,fidelity[k]) for k in ('1','2','4','8')]+[('paired-budget3',factor['3'])]
    rows=[]
    for (k,d),target in zip(configurations,t8):
        v=[d['n']]+[d['means'][a]['utility'] for a in ('optimal','myopic','entropy','cheap','fixed','random','best_open_loop')]
        row('table8/'+k,v,target,[None]+[4]*7);rows.append([k,*v])
    put('table8',['setting','n','optimal','myopic','entropy','cheap','fixed','random','best_open_loop'],rows)
    f5=[];f6=[]
    for model in MODELS:
        g=groups[model]
        for k,x in g['paired_differences'].items():
            f5.append([model,k,x['mean'],*x['ci95'],x['wins'],x['ties'],x['losses'],x['sign_p_one_sided']])
        for k in ('same_path_risk_gated_expected','forced_map_expected','same_path_risk_gated_greedy','forced_map_greedy'):
            x=g['metrics']['regret'][k];f6.append([model,k,x['correct'],x['wrong'],x['defer'],x['cost'],x['utility']])
    put('figure5',['model','comparison','mean','lo95','hi95','wins','ties','losses','sign_p'],f5)
    put('figure6',['model','terminal_policy','correct','wrong','defer','cost','utility'],f6)
    m=groups['pooled']['metrics'];p=groups['pooled']['paired_differences']['imitation_expected']
    row('main_text',[100*(m['regret']['expected']['utility']/m['imitation']['expected']['utility']-1),100*(1-m['regret']['mean_regret']/m['imitation']['mean_regret']),100*(m['regret']['greedy']['utility']/m['imitation']['greedy']['utility']-1),p['mean'],*p['ci95'],p['wins'],p['losses']],[31.83,33.37,7.99,.03544,.02849,.04316,61,3],[2,2,2,5,5,5,None,None])
    assert len(timing_all)==18
    train=sum(x.get('train_seconds',0) or 0 for x in timing_all)
    total=sum(sum(x.get(k,0) or 0 for k in ('load_seconds','train_seconds','eval_seconds','live_audit_seconds')) for x in timing_all)
    row('timing_totals',[train/3600,total/3600],[2.996,3.828],[3,3])
    # Verify the numerical statement for the previous experimental phases.
    math_check=load(C/'math_check.json');assert math_check['exact_oracle_vs_brute']==540 and math_check['robust_prior_corner_checks']==196236 and factor['factor_check']==400
    cpu=load(C/'regret_results.json');row('cpu_expected_greedy',[cpu['aggregate'][a][k] for a in ('imitation','regret') for k in ('stochastic','greedy')],[.1397,.1448,.1731,.1770],[4]*4)
    pre=load(ROOT/'results/npu_preflight/status.json')['metrics'];row('preflight_expected',[pre[a]['expected']['utility'] for a in ARMS],[.10087,.10194,.13225],[5]*3)
    if output is not None:
        output.mkdir(parents=True,exist_ok=True)
        for key,(headers,rows) in tables.items():
            with (output/(key+'.csv')).open('w',newline='',encoding='utf-8') as f:
                writer=csv.writer(f);writer.writerow(headers);writer.writerows(rows)
    print('MANUSCRIPT_NUMERIC_CELLS_PASS',count,'TRAINING_RECORDS',len(losses),'TABLES',6,'FIGURE_DATA',3,flush=True)
    return count
if __name__=='__main__':
    assert not sys.flags.optimize
    ap=argparse.ArgumentParser();ap.add_argument('--export',type=Path);args=ap.parse_args()
    verify(args.export)
