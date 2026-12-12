from src.site_audit import audit

def test_local_findings(tmp_path):
    (tmp_path / "index.html").write_text('<a href="missing.html">missing</a><a href="#bad">bad</a><i id="x"></i><i id="x"></i><img src="a.png">', encoding="utf-8")
    result = audit(tmp_path)
    assert not result["passed"]
    assert {x["type"] for x in result["issues"]} == {"broken_local_link","missing_fragment","duplicate_id","missing_alt"}

def test_valid_site(tmp_path):
    (tmp_path / "index.html").write_text('<a href="#ok">ok</a><p id="ok"></p><img src="a.png" alt="">', encoding="utf-8")
    assert audit(tmp_path)["passed"]
