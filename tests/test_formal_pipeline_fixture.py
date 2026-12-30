"""Validate full analysis/pack pipeline using synthetic software fixtures only."""
import json,math,tempfile,sys,unittest,zipfile
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tools')]
from evidence_value import formal_analysis as fa
from evidence_value.formal_data import formal_rows,ROOT as DATA
from evidence_value.policy_data import reconstruct,root_outcome,F
from evidence_value.core import dump,digest,load
from formal_pack import pack

class PipelineFixture(unittest.TestCase):
    def test_complete_matrix_software_contract(self):
        # One true formal source row, synthetic logits and local dummy bytes.
        # Never written to the real results directories.
        row=formal_rows()[0]
        p=reconstruct(row);actual=[root_outcome(p,q) for q in row['action_ids']]
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);jobs=[]
            plan=load(DATA/'protocol.json')
            for cfg in plan['models']:
                for seed in plan['seeds']:
                    j=root/cfg['slug']/str(seed);j.mkdir(parents=True)
                    jobs.append(dict(model=cfg['slug'],seed=seed,path=str(j.relative_to(root))))
                    dump(j/'protocol.json',dict(formal_panel_sha256=digest(DATA/'supervision_formal.json'),formal_study_protocol_sha256=digest(DATA/'protocol.json')))
                    dump(j/'token_manifest.json',dict(train=[{}]*54,heldout=[dict(id=row['id'])]))
                    live={}
                    for arm in fa.ARMS:
                        fold=j/arm;fold.mkdir()
                        scores=[0.1+float(v['utility'])*(3 if arm=='regret' else 1) for v in actual]
                        exp=[math.exp(z-max(scores)) for z in scores];probs=[z/sum(exp) for z in exp];sel=scores.index(max(scores))
                        expected={k:sum(a*float(b[k]) for a,b in zip(probs,actual)) for k in fa.KEYS}
                        greedy={k:float(actual[sel][k]) for k in fa.KEYS}
                        dump(fold/'rows.json',[dict(id=row['id'],action_ids=row['action_ids'],scores=scores,probabilities=probs,selected=row['action_ids'][sel],expected=expected,greedy=greedy,regret=float(F(row['exact_optimal']))-expected['utility'])])
                        dump(fold/'live_audit_rows.json',[dict(receipt={'status':'DEFER'},observations=[])])
                        live[arm]=dict(episodes=1,verified=0,wrong=0,queries=0);dump(fold/'live_audit_summary.json',live[arm])
                        if arm!='base':
                            (fold/'adapter').mkdir();w=fold/'adapter/adapter_model.safetensors';w.write_bytes(b'SOFTWARE_TEST_FIXTURE_NOT_WEIGHTS')
                            dump(fold/'train_status.json',dict(init='fixture-same-init',end='fixture-updated',input_sha256=digest(j/'token_manifest.json'),steps=54,adapter_hashes={w.name:digest(w)}))
                            (fold/'loss.jsonl').write_text(''.join(json.dumps(dict(step=i,loss=1.,grad_norm=.1))+'\n' for i in range(1,55)))
                    dump(j/'status.json',dict(status='FORMAL_RUN_COMPLETE',model=cfg['slug'],seed=seed,formal_started=True,matched=True,live_audits=live))
            with patch.object(fa,'formal_rows',return_value=[row]):
                result=fa.aggregate(root,jobs)
            self.assertEqual(result['pairs'],1);self.assertEqual(set(result['groups']),{'olmo-hybrid-7b','qwen25-coder-7b','pooled'})
            z=pack(root)
            with zipfile.ZipFile(z) as f:
                self.assertTrue('formal_summary.json' in f.namelist())
                self.assertEqual(len(json.loads(f.read('ARCHIVE_EXCLUDED_WEIGHTS.json'))),12)
                self.assertFalse(any(x.endswith('.safetensors') for x in f.namelist()))
if __name__=='__main__':unittest.main(verbosity=2)
