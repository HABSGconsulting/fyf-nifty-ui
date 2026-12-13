"""Read-only: map NAS indicator codes to names and year ranges, per base year, quarterly. Never prints the token."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from economy_mospi_feed import Api

api = Api(); api.login()
for by in ("2022-23", "2011-12"):
    for code in range(1, 21):
        rows = api.pages("/api/nas/getNASData", {"base_year": by, "series": "Constant", "frequency_code": "2", "indicator_code": str(code), "limit": "100"})
        if not rows:
            continue
        ind = sorted({r.get("indicator") for r in rows}); ys = sorted({r.get("year") for r in rows}); ind2 = sorted({str(r.get("industry")) for r in rows})[:6]
        print(f"{by} code={code:2} rows={len(rows):4} indicator={ind} years={ys[0]}..{ys[-1]} industries={ind2}")
        print("    sample:", {k: v for k, v in rows[0].items() if v is not None})
