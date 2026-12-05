import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from sizheng.core import register_finding, record_run, verdict


def test_register_rejects_incomplete_finding():
    r = register_finding(sink="", chain=["a"], severity="High")
    assert not r["ok"] and "拒收" in r["error"]
    r2 = register_finding(sink="exec", chain=[], severity="High")
    assert not r2["ok"]


def test_register_and_run_issue_token():
    r = register_finding(sink="os.system", chain=["input", "cmd"], severity="Critical")
    assert r["ok"]
    fid = r["finding_id"]
    run = record_run(fid, "python poc.py", 0, "reverse shell connected")
    assert run["ok"] and run["token"].startswith("P-")
    v = verdict(fid)
    assert v["state"] == "已证实" and "凭证" in v["basis"]


def test_failed_run_no_token_verdict_downgrade():
    r = register_finding(sink="eval", chain=["x"], severity="High")
    fid = r["finding_id"]
    run = record_run(fid, "python poc.py", 1, "traceback")
    assert not run["ok"] and "不签发" in run["error"]
    v = verdict(fid)
    assert v["state"] == "不可证，降级"


def test_verdict_without_run_blocks_report():
    r = register_finding(sink="eval", chain=["x"], severity="High")
    v = verdict(r["finding_id"])
    assert v["state"] == "未验证，不得上报"


def test_verdict_unknown_finding():
    v = verdict("F-nope")
    assert not v["ok"] and "未知发现" in v["error"]


def test_runs_append_only():
    r = register_finding(sink="s", chain=["c"], severity="Low")
    fid = r["finding_id"]
    record_run(fid, "cmd1", 1, "fail")
    record_run(fid, "cmd2", 0, "ok output")
    from sizheng.core import _RUNS
    assert len(_RUNS[fid]) == 2 and _RUNS[fid][0]["command"] == "cmd1"
