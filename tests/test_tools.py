import importlib.util, pathlib, unittest
ROOT=pathlib.Path(__file__).parents[1]
def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/"tools"/f"{name}.py"); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
outlier,hook,caption,beats,audit=(load(x) for x in ("outlier","hook_lint","caption_lint","beats","audit"))
class Tools(unittest.TestCase):
    def test_outlier_uses_account_median(self):
        rows=[{"account":"a","title":"x","views":"100"},{"account":"a","title":"y","views":"300"},{"account":"a","title":"z","views":"200"}]
        self.assertEqual(outlier.rank(rows)[0]["outlier_multiple"],1.5)
    def test_hook_flags_greeting(self):
        self.assertIn("weak_opening",hook.lint("Hey guys, welcome")["flags"])
    def test_caption_passes(self):
        self.assertTrue(caption.lint("24 marbles, 4 columns. Watch the click. #process")["pass"])
    def test_caption_rejects_hashtag_wall(self):
        self.assertIn("too_many_hashtags",caption.lint("24 #a #b #c #d #e #f")["flags"])
    def test_beats_valid(self):
        data={"beats":[{"name":"a","seconds":2.5},{"name":"b","seconds":4.5},{"name":"c","seconds":4},{"name":"d","seconds":2.5}]}
        self.assertTrue(beats.check(data)["pass"]); self.assertEqual(beats.check(data)["total_seconds"],13.5)
    def test_beats_rejects_long_opening(self):
        data={"beats":[{"name":"a","seconds":4},{"name":"b","seconds":5},{"name":"c","seconds":4}]}
        self.assertIn("opening_over_3_seconds",beats.check(data)["flags"])
    def test_audit_sends_per_reach_and_missing(self):
        result=audit.audit([{"title":"a","views":"1000","reach":"800","sends":"16"},{"title":"b","views":"2000","reach":"1000","sends":""}])
        by={x["title"]:x for x in result["items"]}
        self.assertEqual(by["a"]["sends_per_reach"],0.02); self.assertIsNone(by["b"]["sends_per_reach"])
if __name__=="__main__": unittest.main()
