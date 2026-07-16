import argparse
import json
import sys
import urllib.parse
import urllib.request


def request(endpoint, params):
    params["format"] = "json"
    url = (
        "https://openprescribing.net/api/1.0/"
        + endpoint
        + "/?"
        + urllib.parse.urlencode(params)
    )
    req = urllib.request.Request(
        url, headers={"User-Agent": "bennett-institute-coding-problem-2026"}
    )
    return json.loads(urllib.request.urlopen(req).read())


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]

    parser = argparse.ArgumentParser()
    parser.add_argument("code")
    parser.add_argument("--weighted", action="store_true")
    args = parser.parse_args(argv)

    assert len(args.code) == 15

    chemical = args.code[:9]

    data = request("bnf_code", {"q": chemical})
    for d in data:
        if d["type"] == "chemical":
            print(d["name"])

    spending = request("spending_by_org", {"org_type": "icb", "code": chemical})

    sizes = {}
    if args.weighted:
        details = request("org_details", {"org_type": "icb", "keys": "total_list_size"})
        for d in details:
            sizes[(d["date"], d["row_id"])] = d["total_list_size"]

    months = {}
    for row in spending:
        months.setdefault(row["date"], []).append(row)

    print()
    for date in sorted(months):
        best_score = -1
        best_name = None
        for row in months[date]:
            if args.weighted:
                score = row["items"] / sizes[(row["date"], row["row_id"])]
            else:
                score = row["items"]
            if score >= best_score:
                best_score = score
                best_name = row["row_name"]
        print(date + " " + best_name)


if __name__ == "__main__":
    main(sys.argv[1:])
