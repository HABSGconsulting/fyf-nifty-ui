"""Read-only: find working parameters for MoSPI NAS endpoints. Prints short answers; never the token."""
import itertools, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from economy_mospi_feed import Api

api = Api(); api.login()
def show(p, params):
    j = api.get(p, {"limit": "5", **params})
    t = json.dumps(j)[:380]
    print(p, params, "->", t)
    return j

for p in ("/api/nas/getNASIndicatorList", "/api/nas/getNASFilter", "/api/nas/getNasFilter", "/api/nas/getNASFilterByBaseYear"):
    for ps in ({"base_year": "2022-23"}, {"base_year": "2011-12"}, {"base_year": "2022-23", "series": "Current"}, {"series": "Current"}, {"frequency_code": "Quarterly"}):
        j = show(p, ps)
for by, se, fq in itertools.product(("2022-23", "2011-12"), ("Current", "Constant"), ("Quarterly", "Annual")):
    show("/api/nas/getNASData", {"base_year": by, "series": se, "frequency_code": fq})
for fq in ("1", "2", "Q", "A"):
    show("/api/nas/getNASData", {"base_year": "2022-23", "series": "Current", "frequency_code": fq, "indicator_code": "1"})
