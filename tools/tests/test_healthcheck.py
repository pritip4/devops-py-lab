import healthcheck
from healthcheck import check, main


def test_passes_on_first_try():
    result = check("http://x", fetch=lambda url, timeout: 200, sleep=lambda s: None)
    assert result["ok"] is True
    assert len(result["attempts"]) == 1


def test_retries_then_passes():
    codes = iter([0, 503, 200])
    result = check("http://x", fetch=lambda url, timeout: next(codes), sleep=lambda s: None)
    assert result["ok"] is True
    assert [a["code"] for a in result["attempts"]] == [0, 503, 200]


def test_fails_after_all_retries_without_sleeping_after_the_last():
    sleeps = []
    result = check("http://x", retries=3, delay=5, fetch=lambda url, timeout: 404, sleep=sleeps.append)
    assert result["ok"] is False
    assert sleeps == [5, 5]


def test_main_exit_codes(monkeypatch):
    monkeypatch.setattr(healthcheck, "fetch_status", lambda url, timeout: 200)
    assert main(["http://x", "--retries", "2", "--delay", "0"]) == 0
    monkeypatch.setattr(healthcheck, "fetch_status", lambda url, timeout: 404)
    assert main(["http://x", "--retries", "2", "--delay", "0"]) == 1
