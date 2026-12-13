import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import cpi_core as C


def build(months=22):
    import random
    random.seed(3)
    wdiv = {C.FOOD: .37, C.HOUSING: .17, "Transport": .09, "Health": .06, "Other A": .31}
    wgrp = {C.FUEL: .2, "Rent": .6, "Maint": .12, "Water": .08}
    rows, level = [], {k: 100.0 for k in list(wdiv) + list(wgrp)}
    for i in range(months):
        ym = f"{2025 + i // 12}-{i % 12 + 1:02d}"
        for k in level:
            level[k] *= 1 + random.uniform(-.004, .01)
        g = {k: level[k] for k in wgrp}
        hous = sum(wgrp[k] * g[k] for k in wgrp)
        div = {k: level[k] for k in wdiv}
        div[C.HOUSING] = hous
        gen = sum(wdiv[k] * div[k] for k in wdiv)
        rows.append(dict(division=C.GEN, group="", ym=ym, index=gen))
        for k, v in div.items():
            rows.append(dict(division=k, group="", ym=ym, index=v))
        for k, v in g.items():
            rows.append(dict(division=C.HOUSING, group=k, ym=ym, index=v))
    return rows, wdiv, wgrp


class CoreTest(unittest.TestCase):
    def test_weights_recovered_and_core_published(self):
        rows, wdiv, wgrp = build()
        series, info = C.core_series(rows)
        self.assertIsNotNone(series, info)
        self.assertAlmostEqual(info["w_food"], .37, places=2)
        self.assertAlmostEqual(info["w_fuel"], .17 * .2, places=2)
        self.assertEqual(len(series), 10)                       # 22 months -> YoY from month 13

    def test_refuses_when_fit_is_bad(self):
        rows, _, _ = build()
        for r in rows:
            if r["division"] == "Transport":
                r["index"] += (hash(r["ym"]) % 17)              # breaks parent = sum(w x child)
        series, info = C.core_series(rows)
        self.assertIsNone(series)

    def test_short_history_not_published(self):
        rows, _, _ = build(8)
        self.assertIsNone(C.core_series(rows)[0])


if __name__ == "__main__":
    unittest.main()
