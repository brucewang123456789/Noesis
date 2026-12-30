"""Evidence-only mode must not accept forged or missing weight receipts."""
import json,sys,tempfile,unittest,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tools')]
from evidence_value.formal_analysis import validate_run
from evidence_value.formal_data import formal_rows
from evidence_value.core import load
class ArchiveReceiptTests(unittest.TestCase):
    def test_forged_and_missing_receipt(self):
        r=ROOT/'results/formal';job=load(r/'completed_jobs.json')[0]
        ex={n[len(job['path'])+1:]:h for n,h in load(r/'ARCHIVE_EXCLUDED_WEIGHTS.json').items() if n.startswith(job['path']+'/')}
        folder=r/job['path']; rows=formal_rows()
        # The invalid receipt is rejected before scoring or aggregation.
        bad=dict(ex)
        first=next(iter(bad));bad[first]='0'*64
        with self.assertRaises(AssertionError):
            validate_run(folder,rows,{},job['model'],job['seed'],archived_weight_hashes=bad)
        with self.assertRaises(KeyError):
            validate_run(folder,rows,{},job['model'],job['seed'],archived_weight_hashes={})
        with self.assertRaises(FileNotFoundError):
            validate_run(folder,rows,{},job['model'],job['seed'])
if __name__=='__main__':unittest.main(verbosity=2)
