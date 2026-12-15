import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
import store_sync as app

class SyncTests(unittest.TestCase):
    def batch(self):
        return dict(N=[[0,'123','4','example','2026.12.15. 10:00','100','정상','','']],
                    O=[['100','fixture','test','','4.75','2026-12-15 10:01']],N_total=1,O_total=1)
    def test_same_id_independent_channels(self):
        result=app.clean_batch(self.batch())
        self.assertEqual(result['O']['100']['평균별점'],'4.75')
        self.assertEqual(result['N']['100'][2],'4')
    def test_duplicate_or_missing(self):
        batch=self.batch()
        batch['N_total']=2
        with self.assertRaises(ValueError):app.clean_batch(batch)
        batch['N']*=2
        with self.assertRaises(ValueError):app.clean_batch(batch)
    def test_bad_rating(self):
        batch=self.batch();batch['O'][0][4]='6'
        with self.assertRaises(ValueError):app.clean_batch(batch)
    def test_ingest(self):
        with TemporaryDirectory() as d,patch.object(app,'N_COUNTS',{}),patch.object(app,'FEED',Path(d)/'test.json'),patch.object(app,'DATA',Path(d)):
            (Path(d)/'seller-base-20261215.json').write_text('{"ohouse":{}}')
            b=self.batch()
            self.assertEqual(app.ingest(b).count('신규 1'),2)
            self.assertEqual(app.ingest(b).count('신규 0'),2)
            b['N'][0][6]='블라인드'
            self.assertIn('비공개 1',app.ingest(b))
            self.assertEqual(app.get(app.FEED,{})['N']['100'][6],'블라인드')
    def test_markup(self):
        s='<head></head><!--@contents-->'
        block=app.bundle({'P000000V':[[0]]},'sfr-0123456789ab')
        self.assertIn('"21":1',block)
        layout=app.merge(s,block)
        self.assertEqual(layout,app.merge(layout,block))
        with self.assertRaises(ValueError):app.merge(layout+app.START,block)
    def test_number(self):
        self.assertEqual(app.sku_number('P00000IG'),214)
        self.assertEqual(app.sku_number('P000000V'),21)
        with self.assertRaises(ValueError):app.sku_number('none')
if __name__=='__main__':unittest.main()
