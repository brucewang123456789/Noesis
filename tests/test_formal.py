"""Confirmatory infrastructure/analysis tests; no invented NPU acceptance."""
import ast,hashlib,json,sys,tempfile,zipfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tools')]
from evidence_value.formal_data import validate_formal,formal_rows
from evidence_value.formal_analysis import statistic,trajectory_ablation,panel_baselines
from evidence_value.policy_data import reconstruct
from evidence_value.core import dump
from formal_pack import pack
from formal_run import release_check,verified_completed,files

class FormalTests(unittest.TestCase):
    def test_frozen_functions(self):
        a=ast.parse((ROOT/'src/evidence_value/train.py').read_text());b=ast.parse((ROOT/'src/evidence_value/formal_train.py').read_text())
        for n in ('init','param_hash','scores','losses','train','evaluate','summary'):
            pick=lambda tree:next(x for x in ast.walk(tree) if isinstance(x,ast.FunctionDef) and x.name==n)
            self.assertEqual(ast.dump(pick(a)),ast.dump(pick(b)))
        release_check()
    def test_dataset(self):
        report=validate_formal()
        self.assertEqual(report['pairs'],64)
        self.assertEqual(report['sources'],128)
    def test_exact_baselines(self):
        r=formal_rows()[0];p=reconstruct(r)
        for q,v in zip(r['action_ids'],r['exact_q']):
            out=trajectory_ablation(p,q)
            from fractions import Fraction as F
            self.assertEqual(out['gated']['utility'],F(v))
            self.assertEqual(out['gated']['cost'],out['forced_map']['cost'])
            self.assertEqual(out['gated']['wrong'],0)
        d=panel_baselines([r])[r['id']]
        self.assertGreaterEqual(d['oracle'],d['two_step'])
        self.assertGreaterEqual(d['oracle'],d['uniform'])
    def test_statistic(self):
        v=statistic([.1]*8,'fixture',1000)
        self.assertAlmostEqual(v['mean'],.1)
        self.assertAlmostEqual(v['ci95'][0],.1)
        self.assertEqual(v['wins'],8)
        self.assertAlmostEqual(v['sign_p_one_sided'],1/256)
    def test_resume_and_pack(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t);folder=p/'model/seed-17/attempt-1';folder.mkdir(parents=True)
            dump(folder/'status.json',{'status':'FORMAL_RUN_COMPLETE'})
            (folder/'adapter.safetensors').write_bytes(b'fixture')
            (folder/'console.log').write_text('fixture, not experimental evidence')
            dump(folder/'DONE.json',files(folder))
            self.assertTrue(verified_completed(folder))
            (folder/'console.log').write_text('modified')
            with self.assertRaises(AssertionError):verified_completed(folder)
            z=pack(p)
            with zipfile.ZipFile(z) as f:
                self.assertIsNone(f.testzip());self.assertFalse(any(n.endswith('.safetensors') for n in f.namelist()))
                self.assertTrue(json.loads(f.read('ARCHIVE_EXCLUDED_WEIGHTS.json')))
if __name__=='__main__':unittest.main(verbosity=2)
