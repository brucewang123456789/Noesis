"""Validate infrastructure selection, model identity and dispatch without faking NPU acceptance."""
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from runtime_profile import Runtime, from_profile, verified_reuse, dump_json
import launch
from prepare_model import atomic_lock, verify_reference, REPO, SLUG, reference


def sha(data): return hashlib.sha256(data).hexdigest()


class Infrastructure(unittest.TestCase):
    def fixture(self,t):
        root=Path(t)/"old"
        py=root/".venv-trl/bin/python"
        py.parent.mkdir(parents=True);py.symlink_to(sys.executable)
        pkg=root/".venv-trl/lib/python3.11/site-packages";pkg.mkdir(parents=True)
        lock=root/"models/models.lock.json";dump_json(lock,{SLUG:{"repo":REPO}})
        good=root/"runs/cann-preflight-001"; good.mkdir(parents=True)
        overlay=good/"overlay";overlay.mkdir()
        dump_json(good/"runtime.json",{"overlay":str(overlay)})
        dump_json(good/"status.json",{"status":"PASSED"})
        failed=root/"runs/cann-preflight-002";failed.mkdir()
        bad=failed/"overlay";bad.mkdir()
        dump_json(failed/"runtime.json",{"overlay":str(bad)})
        dump_json(failed/"status.json",{"status":"FAILED"})
        missing=root/"runs/cann-preflight-003";missing.mkdir()
        dump_json(missing/"runtime.json",{"overlay":str(missing/"nope")})
        dump_json(missing/"status.json",{"status":"PASSED"})
        return root,py,pkg,lock,overlay,good

    def test_verified_reuse_read_only_and_dispatch(self):
        with tempfile.TemporaryDirectory() as t:
            root,py,pkg,lock,overlay,good=self.fixture(t)
            before={str(p.relative_to(root)):sha(p.read_bytes()) for p in root.rglob("*") if p.is_file()}
            rt=verified_reuse(root)
            self.assertEqual((rt.python,rt.overlay,rt.extra_paths,rt.model_lock),(py,overlay,(pkg,),lock))
            self.assertEqual(rt.environment({"PATH":"/bin","PYTHONPATH":"/original"})["PYTHONPATH"],
                             os.pathsep.join([str(overlay),str(pkg),"/original"]))
            with patch("launch.subprocess.call",return_value=0) as call:
                self.assertEqual(launch.main(["preflight","--reuse-root",str(root)]),0)
                args,kw=call.call_args
                self.assertEqual(args[0],["bash",str(ROOT/"run_verified.sh"),"preflight","--model-lock",str(lock)])
                self.assertEqual(kw["env"]["PYTHON"],str(py))
                self.assertTrue(kw["env"]["PYTHONPATH"].startswith(str(overlay)+os.pathsep+str(pkg)))
                self.assertEqual(kw["env"]["HF_HUB_OFFLINE"],"1")
            with self.assertRaises(RuntimeError):
                launch.main(["preflight","--reuse-root",str(root),"--stage=replication"])
            after={str(p.relative_to(root)):sha(p.read_bytes()) for p in root.rglob("*") if p.is_file()}
            self.assertEqual(before,after)
            dump_json(good/"status.json",{"status":"FAILED"})
            with self.assertRaises(RuntimeError): verified_reuse(root)

    def test_profile_and_missing_overlay(self):
        with tempfile.TemporaryDirectory() as t:
            root,py,pkg,lock,overlay,good=self.fixture(t)
            f=Path(t)/"profile.json"
            dump_json(f,dict(status="PASSED",python=str(py),overlay=str(overlay),extra_paths=[str(pkg)],model_lock=str(lock)))
            self.assertEqual(from_profile(f).python,py)
            dump_json(f,dict(status="FAILED",python=str(py)))
            with self.assertRaises(RuntimeError):from_profile(f)

    def test_model_reference_integrity_and_relocation(self):
        ref=reference()
        self.assertEqual(ref["revision"],"c03e6d358207e414f1eca0bb1891e29f1db0e242")
        self.assertEqual(len(ref["files"]),13)
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)/"model";root.mkdir()
            content=b"model-identity-fixture"
            (root/"weights.safetensors").write_bytes(content)
            expected={"files":{"weights.safetensors":sha(content)}}
            self.assertEqual(verify_reference(root,expected),expected["files"])
            (root/"extra").write_text("x")
            with self.assertRaises(ValueError):verify_reference(root,expected)
            (root/"extra").unlink()
            (root/"weights.safetensors").write_bytes(b"wrong")
            with self.assertRaises(ValueError):verify_reference(root,expected)
            lock=Path(t)/"lock.json"
            entry=dict(repo=REPO,revision=ref["revision"],path=str(root),files=expected["files"])
            atomic_lock(lock,entry)
            atomic_lock(lock,dict(entry,path="/relocated/model"))
            self.assertEqual(json.loads(lock.read_text())[SLUG]["path"],"/relocated/model")
            old=lock.read_bytes()
            with self.assertRaises(ValueError):atomic_lock(lock,dict(entry,revision="different"))
            self.assertEqual(lock.read_bytes(),old)

    def test_reference_archive_immutable(self):
        import zipfile
        p=ROOT/"reference/EvidenceValue_NPU_Preflight_910B.zip"
        self.assertEqual(sha(p.read_bytes()),"636d52d734c341e3711aed47ddb63c3ae8e8d84452893fa8a928f9123bb469af")
        with zipfile.ZipFile(p) as z:self.assertIsNone(z.testzip())

if __name__=="__main__":
    unittest.main(verbosity=2)
