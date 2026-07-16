import json
import urllib.request

from optool import main

BNF_CODE = [
    {"type": "chemical", "id": "1304000H0", "name": "Clobetasone butyrate"},
    {"type": "product", "id": "1304000H0AA", "name": "Clobetasone butyrate (Topical)"},
]

SPENDING = [
    {
        "date": "2024-01-01",
        "row_id": "AAA",
        "row_name": "NHS ALPHA INTEGRATED CARE BOARD",
        "items": 100,
    },
    {
        "date": "2024-01-01",
        "row_id": "BBB",
        "row_name": "NHS BETA INTEGRATED CARE BOARD",
        "items": 50,
    },
    {
        "date": "2024-02-01",
        "row_id": "AAA",
        "row_name": "NHS ALPHA INTEGRATED CARE BOARD",
        "items": 40,
    },
    {
        "date": "2024-02-01",
        "row_id": "BBB",
        "row_name": "NHS BETA INTEGRATED CARE BOARD",
        "items": 60,
    },
]

ORG_DETAILS = [
    {
        "date": "2024-01-01",
        "row_id": "AAA",
        "row_name": "NHS ALPHA INTEGRATED CARE BOARD",
        "total_list_size": 100000,
    },
    {
        "date": "2024-01-01",
        "row_id": "BBB",
        "row_name": "NHS BETA INTEGRATED CARE BOARD",
        "total_list_size": 10000,
    },
    {
        "date": "2024-02-01",
        "row_id": "AAA",
        "row_name": "NHS ALPHA INTEGRATED CARE BOARD",
        "total_list_size": 10000,
    },
    {
        "date": "2024-02-01",
        "row_id": "BBB",
        "row_name": "NHS BETA INTEGRATED CARE BOARD",
        "total_list_size": 100000,
    },
]


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def read(self):
        return json.dumps(self.payload).encode()


def fake_urlopen(req):
    url = req.full_url
    if "bnf_code" in url:
        return FakeResponse(BNF_CODE)
    if "spending_by_org" in url:
        return FakeResponse(SPENDING)
    if "org_details" in url:
        return FakeResponse(ORG_DETAILS)
    raise AssertionError(url)


def test_unweighted(monkeypatch, capsys):
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    main(["1304000H0AAAAAA"])
    out = capsys.readouterr().out
    assert out.startswith("Clobetasone butyrate\n")
    assert "2024-01-01 NHS ALPHA INTEGRATED CARE BOARD" in out
    assert "2024-02-01 NHS BETA INTEGRATED CARE BOARD" in out


def test_weighted(monkeypatch, capsys):
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    main(["--weighted", "1304000H0AAAAAA"])
    out = capsys.readouterr().out
    assert out.startswith("Clobetasone butyrate\n")
    assert "2024-01-01 NHS BETA INTEGRATED CARE BOARD" in out
    assert "2024-02-01 NHS ALPHA INTEGRATED CARE BOARD" in out
