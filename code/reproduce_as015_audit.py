"""Reproduce headline statistics for Space Dealer AS-015 from packaged Gaia DR4 & HEASARC tables."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import fisher_exact, spearmanr

DATA = Path(__file__).resolve().parent.parent / "data"


def main() -> None:
    fhist = pd.read_csv(DATA / "dr4_vst_allsky_8p39m_freq_hist_0p1.csv")
    hk = pd.read_csv(DATA / "dr4_vst_basic_angle_harmonics_k1_18.csv")
    df99 = pd.read_csv(DATA / "dr4_vst_99_coherent_44s_subms_catalog.csv", dtype={"source_id": str})
    ctrl = pd.read_csv(DATA / "dr4_vst_99_incoherent_controls.csv", dtype={"source_id": str})

    n_tot = int(fhist["n_stars"].sum())
    dist_4k = np.abs(fhist["f_center"] - 4.0 * np.round(fhist["f_center"] / 4.0))
    n_050 = int(fhist[dist_4k <= 0.50]["n_stars"].sum())
    rho, p_rho = spearmanr(hk["ba_phase_err_deg"], hk["n_stars"])

    w47 = df99[(df99["hemisphere"] == "WEST_eRASS1") & df99["bp_rp"].notna()]
    _, p_all = fisher_exact([[int(df99["xray_any"].sum()), len(df99) - int(df99["xray_any"].sum())], [int(ctrl["xray_any"].sum()), len(ctrl) - int(ctrl["xray_any"].sum())]], alternative="greater")
    _, p_west = fisher_exact([[int((w47["erass1_n"] > 0).sum()), len(w47) - int((w47["erass1_n"] > 0).sum())], [int(ctrl["xray_any"].sum()), len(ctrl) - int(ctrl["xray_any"].sum())]], alternative="greater")

    print(json.dumps({
        "n_total_vst": n_tot,
        "pct_within_0p50_4k": round(100.0 * n_050 / n_tot, 2),
        "spearman_rho": round(float(rho), 4),
        "spearman_p": float(p_rho),
        "west_erass1_purity": f"{int((w47['erass1_n']>0).sum())}/{len(w47)}",
        "all99_xray": f"{int(df99['xray_any'].sum())}/{len(df99)}",
        "ctrl99_xray": f"{int(ctrl['xray_any'].sum())}/{len(ctrl)}",
        "fisher_p_all99": float(p_all),
        "fisher_p_west47": float(p_west),
    }, indent=2))


if __name__ == "__main__":
    main()
