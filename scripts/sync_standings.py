"""Copies the league table and our team's results from the public portal into standings.json."""
import json, urllib.request

SRC = "https://wheelchair-basketball.vercel.app/api/leagues"
LEAGUE = "15753"
TEAM_KEY = "הגולן"

req = urllib.request.Request(SRC, headers={"User-Agent": "golan-wheels-sync"})
with urllib.request.urlopen(req, timeout=30) as r:
    data = json.load(r)
lg = data["leagues"][LEAGUE]
out = {
    "source": "wheelchair-basketball.vercel.app",
    "lastSync": lg.get("lastSync"),
    "stale": bool(lg.get("stale")),
    "teamKey": TEAM_KEY,
    "standings": [{k: x.get(k) for k in ("name", "gp", "w", "l", "pf", "pa", "pts")} for x in lg.get("standings", [])],
    "results": [{k: x.get(k) for k in ("round", "date", "home", "away", "homeScore", "awayScore")}
                for x in lg.get("results", []) if TEAM_KEY in (x.get("home", "") + x.get("away", ""))],
    "upcoming": [{k: x.get(k) for k in ("round", "date", "time", "home", "away", "venue")}
                 for x in lg.get("upcoming", []) if TEAM_KEY in (x.get("home", "") + x.get("away", ""))],
}
with open("standings.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("teams", len(out["standings"]), "our results", len(out["results"]), "our upcoming", len(out["upcoming"]))
