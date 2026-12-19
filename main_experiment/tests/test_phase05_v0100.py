import unittest
from main_experiment.phase05_v0100 import bh, plan, finalize, validate_cue_slots

def x(n):
    return dict(id=f"c01-{n:02}",category="cat",generation_rank=n,excluded_reasons=[])
def rank(x):
    return dict(x=x,y_candidates=[dict(pair_id=x["id"]+f"-{i:02}",rank=i,exploration_allowed=True) for i in range(1,6)])
def result(pid,p,auc):
    return dict(pair_id=pid,mode="confirm",formal_adopted=False,L24_auc=auc,L24_p_uncorrected=p,layers=[dict(layer=i,auc=auc,p_uncorrected=p,permutations=9999) for i in range(1,25)])
class Phase05Tests(unittest.TestCase):
    def test_bh(self):
        self.assertEqual(bh([.01,.04,.03,.002]),[.02,.04,.04,.008])
        with self.assertRaises(ValueError): bh([float("nan")])
    def test_rank_and_exhaustion(self):
        a,b=x(1),x(11); ranks={a["id"]:rank(a),b["id"]:rank(b)}
        d={}
        for i in range(1,6):
            pid=a["id"]+f"-{i:02}"
            self.assertEqual(plan([a,b],ranks,d)["active"][0]["pair_id"],pid)
            d[pid]=dict(pair_id=pid,decision="fail",reason="cue_exhausted")
        self.assertEqual(plan([a,b],ranks,d)["active"][0]["x"],b)
    def test_first_pass(self):
        a=x(1);pid=a["id"]+"-01"
        d={pid:dict(pair_id=pid,decision="pass",probe_pass=True,cue_pass=True)}
        self.assertEqual(plan([a],{a["id"]:rank(a)},d)["passed"][0]["pair_id"],pid)
    def test_missing_rank(self):
        a=x(1)
        self.assertFalse(plan([a],{}, {})["complete"])
    def test_bh_full_family(self):
        e=[dict(pair_id="a",category="cat"),dict(pair_id="b",category="cat")]
        r=finalize(e,{"a":result("a",.04,.9),"b":result("b",.9,.4)})
        self.assertFalse(r[0]["selected"])
        self.assertEqual(r[0]["layers"][-1]["q"],.08)
        with self.assertRaises(ValueError): finalize(e,{"a":result("a",.01,.9)})
    def test_fixed_order_cap(self):
        e=[dict(pair_id=str(i),category="cat") for i in range(8)]
        r=finalize(e,{str(i):result(str(i),.001,.81+i*.01) for i in range(8)})
        self.assertEqual([v["pair_id"] for v in r if v["selected"]],list("01234"))

    def test_unresolved_prior_rank_blocks_freeze(self):
        xs=[x(i) for i in range(1,11)]
        ranks={a["id"]:rank(a) for a in xs}
        decisions={a["id"]+"-01":dict(pair_id=a["id"]+"-01",decision="pass",probe_pass=True,cue_pass=True) for a in xs[1:]}
        state=plan(xs,ranks,decisions)
        self.assertFalse(state["complete"])
        self.assertEqual(len(state["passed"]),7)
        self.assertEqual(state["active"][0]["x"],xs[0])
    def test_reserve_rank_missing(self):
        xs=[x(1),x(11)]
        d={xs[0]["id"]+f"-{i:02}":dict(pair_id=xs[0]["id"]+f"-{i:02}",decision="fail") for i in range(1,6)}
        state=plan(xs,{xs[0]["id"]:rank(xs[0])},d)
        self.assertFalse(state["complete"])
        self.assertEqual(state["missing_rank"],[xs[1]["id"]])
    def test_cue_slots_and_audit(self):
        rows=[dict(id=f"{b}-{t}",band=b,type=t) for b in (1,2,3,4,5,"unrelated") for t in "abcd"]
        audits=[dict(id=f"{b}-a",decision="pass",reviewer="R",reason="valid",seed=42,timestamp="2026-12-12") for b in (1,2,3,4,5,"unrelated")]
        cue=dict(rows=rows,human_audit=audits)
        validate_cue_slots(cue)
        with self.assertRaises(ValueError): validate_cue_slots(dict(cue,human_audit=audits[:-1]))
        with self.assertRaises(ValueError): validate_cue_slots(dict(cue,rows=rows[:-1]+[rows[0]]))


class ConceptScaleTests(unittest.TestCase):
    """100-concept configuration (5 categories x 20) flows from experiment.json."""
    def setUp(self):
        from main_experiment.common import validation
        self.validation=validation
        self.previous=validation._CONFIG_PROFILE
        self.addCleanup(validation.select_config_profile,self.previous)

    def test_profiles(self):
        # Missing keys fall back to the original 50-X / 8-pairs-per-category / 5-selected design.
        original=self.validation.concept_scale({"categories":list("abcde")})
        self.assertEqual((original["x_total"],original["max_pairs"],original["selected_per_category"]),(50,40,5))
        self.validation.select_config_profile("v0100")
        scale=self.validation.concept_scale()
        self.assertEqual(scale["categories"],5)
        self.assertEqual((scale["x_total"],scale["max_pairs"],scale["selected_per_category"]),(100,100,20))

    def test_plan_uses_all_twenty_x_and_twenty_pairs_per_category(self):
        self.validation.select_config_profile("v0100")
        cats=[f"cat{i}" for i in range(5)]
        xs=[dict(id=f"c{c:02}-{n:02}",category=cats[c],generation_rank=n,excluded_reasons=[]) for c in range(5) for n in range(1,21)]
        ranks={a["id"]:rank(a) for a in xs}
        # Every first Y passes: 20 pairs per category (=100) and no X is held back as reserve.
        decisions={a["id"]+"-01":dict(pair_id=a["id"]+"-01",decision="pass",probe_pass=True,cue_pass=True) for a in xs}
        state=plan(xs,ranks,decisions)
        self.assertEqual(len(state["passed"]),100)
        self.assertTrue(state["complete"])
        self.assertEqual(state["active"],[])
        # Legacy defaults still stop at 8 pairs per category.
        self.validation.select_config_profile("legacy")
        self.assertEqual(len(plan(xs,ranks,decisions)["passed"]),40)

    def test_finalize_cap_follows_config(self):
        entries=[dict(pair_id=f"p{i:02}",category="cat") for i in range(25)]
        results={e["pair_id"]:result(e["pair_id"],.001,.9) for e in entries}
        self.validation.select_config_profile("legacy")
        self.assertEqual(sum(r["selected"] for r in finalize(entries,results)),5)
        self.validation.select_config_profile("v0100")
        self.assertEqual(sum(r["selected"] for r in finalize(entries,results)),20)
