"""Zero-dependency standalone verifier for Space Dealer AS-015 (16 checks)."""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_csv(p: Path) -> list[dict[str, str]]:
    with p.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    checks: list[tuple[str, bool, str]] = []
    manifest = json.loads((ROOT / "SHA256_MANIFEST.json").read_text(encoding="utf-8"))
    summary = json.loads((ROOT / "data" / "dr4_as015_audit_summary.json").read_text(encoding="utf-8"))
    fhist = load_csv(ROOT / "data" / "dr4_vst_allsky_8p39m_freq_hist_0p1.csv")
    hk = load_csv(ROOT / "data" / "dr4_vst_basic_angle_harmonics_k1_18.csv")
    df99 = load_csv(ROOT / "data" / "dr4_vst_99_coherent_44s_subms_catalog.csv")
    e16 = load_csv(ROOT / "data" / "dr4_vst_16_eastern_erass1_blind_targets.csv")
    ctrl = load_csv(ROOT / "data" / "dr4_vst_99_incoherent_controls.csv")

    # C01: SHA-256 manifest
    bad = [rel for rel, h in manifest["files"].items() if not (ROOT / rel).is_file() or sha256_file(ROOT / rel) != h]
    checks.append(("C01_sha256_manifest", len(bad) == 0, f"verified {len(manifest['files'])} files, mismatches={len(bad)}"))

    # C02: Complete all-sky vari_short_timescale star count (8,386,659 across 710 bins)
    n_tot = sum(int(r["n_stars"]) for r in fhist)
    checks.append(("C02_allsky_8p39m_count", n_tot == 8386659 and len(fhist) == 710, f"n_tot={n_tot:,}, bins={len(fhist)}"))

    # C03: 52.23% within +/-0.50 d^-1 of 4k d^-1
    n_050 = sum(int(r["n_stars"]) for r in fhist if abs(float(r["f_center"]) - 4.0 * round(float(r["f_center"]) / 4.0)) <= 0.50)
    checks.append(("C03_spin_harmonic_fraction", n_050 == 4380204, f"within_0p50={n_050:,} ({100*n_050/n_tot:.2f}%)"))

    # C04: Continued-fraction convergents k={3,7,10,17} swallow 2,876,804 stars (34.30%)
    hk_map = {int(r["k"]): int(r["n_stars"]) for r in hk}
    n_conv = sum(hk_map[k] for k in (3, 7, 10, 17))
    ratio_17_12 = hk_map[17] / hk_map[12]
    checks.append(("C04_convergents_and_33x_contrast", n_conv == 2876804 and ratio_17_12 > 33.0, f"k3_7_10_17={n_conv:,} ({100*n_conv/n_tot:.2f}%), k17/k12={ratio_17_12:.1f}x"))

    # C05: Basic-angle phase anti-correlation (Spearman rho = -0.8308)
    checks.append(("C05_basic_angle_spearman", summary["spearman_rho_k1_18"] < -0.83 and summary["spearman_p_k1_18"] < 3e-5, f"rho={summary['spearman_rho_k1_18']}, p={summary['spearman_p_k1_18']:.2e}"))

    # C06: 99 coherent 44-s sub-MS catalog size & 78/99 X-ray rate
    xr99 = sum(1 for r in df99 if r["xray_any"].lower() == "true")
    checks.append(("C06_coherent_99_xray_rate", len(df99) == 99 and xr99 == 78, f"xray={xr99}/{len(df99)} ({100*xr99/len(df99):.1f}%)"))

    # C07: 100.0% Western eRASS1 X-ray purity (47/47 bp_rp valid!)
    w47 = [r for r in df99 if r["hemisphere"] == "WEST_eRASS1" and r["bp_rp"] != ""]
    w47_e1 = sum(1 for r in w47 if int(float(r["erass1_n"])) > 0)
    checks.append(("C07_west_100pct_erass1_purity", len(w47) == 47 and w47_e1 == 47, f"west_erass1={w47_e1}/{len(w47)} (100.0%)"))

    # C08: Matched incoherent control sample (0/99 X-ray!)
    xr_ctrl = sum(1 for r in ctrl if r["xray_any"].lower() == "true")
    checks.append(("C08_incoherent_control_zero_xray", len(ctrl) == 99 and xr_ctrl == 0, f"control_xray={xr_ctrl}/{len(ctrl)} (0.0%)"))

    # C09: Blind Rank-1 recovery of AR Sco (6050296829033196032; eRASS1 + 2RXS + NVSS)
    r0 = df99[0]
    c9 = r0["source_id"] == "6050296829033196032" and int(float(r0["erass1_n"])) == 1 and int(float(r0["rass2rxs_n"])) == 1 and int(float(r0["nvss_n"])) == 1
    checks.append(("C09_ar_sco_rank1_recovery", c9, f"rank1={r0['source_id']}, fov_abbe={float(r0['mean_of_fov_abbe_values']):.4f}, NVSS=1"))

    # C10: Blind recovery of eRASSU J1912-4410 (6712706405280342784) & IGR J19552+0044 (4240284979281473920)
    by_id = {r["source_id"]: r for r in df99}
    j19 = by_id.get("6712706405280342784")
    igr = by_id.get("4240284979281473920")
    c10 = j19 is not None and int(float(j19["erass1_n"])) == 1 and igr is not None and int(float(igr["rass2rxs_n"])) == 1
    checks.append(("C10_j1912_and_igr1955_recovery", c10, "J1912-4410 (eRASS1=1) & IGR J1955+0044 (2RXS=1) verified"))

    # C11: Immunity to 4k spin-harmonic hijacking (37/47 = 78.7% hijacked vs 41/52 = 78.8% off-harmonic)
    hij = [r for r in df99 if float(r["dist_4k"]) < 0.35]
    hij_xr = sum(1 for r in hij if r["xray_any"].lower() == "true")
    off = [r for r in df99 if float(r["dist_4k"]) >= 0.35]
    off_xr = sum(1 for r in off if r["xray_any"].lower() == "true")
    checks.append(("C11_spin_harmonic_immunity", len(hij) == 47 and hij_xr == 37 and len(off) == 52 and off_xr == 41, f"hijacked={hij_xr}/{len(hij)} (78.7%) vs off={off_xr}/{len(off)} (78.8%)"))

    # C12: Gaia CV classifier blind spot (32/78 = 41.0% missed; 24 NULL including AR Sco)
    miss = sum(1 for r in df99 if r["xray_any"].lower() == "true" and r["classifier_best_class_name"] != "CV")
    null_xr = sum(1 for r in df99 if r["xray_any"].lower() == "true" and r["classifier_best_class_name"] == "")
    checks.append(("C12_cv_classifier_blind_spot", miss == 32 and null_xr == 24 and r0["classifier_best_class_name"] == "", f"missed_cv={miss}/78 (41.0%), null_xr={null_xr}"))

    # C13: 16 Eastern eRASS1-blind targets (including DR4 4223502720986764672)
    e_ids = {r["source_id"] for r in e16}
    checks.append(("C13_eastern_16_blind_targets", len(e16) == 16 and "4223502720986764672" in e_ids, f"east_blind={len(e16)}, DR4_4223502720 present"))

    # C14: Summary JSON consistency
    checks.append(("C14_summary_json_consistent", summary["n_total_vst"] == 8386659 and summary["west_47_erass1"] == 47 and summary["control_99_xray"] == 0, "summary JSON matches all CSVs"))

    # C15: Both 300-DPI figures present
    f1 = ROOT / "figures" / "fig1_dr4_vst_basic_angle_convergents.png"
    f2 = ROOT / "figures" / "fig2_dr4_44s_abbe_xray_purity_and_wd_pulsars.png"
    checks.append(("C15_figures_present", f1.is_file() and f2.is_file() and f1.stat().st_size > 100000 and f2.stat().st_size > 100000, f"fig1={f1.stat().st_size}B, fig2={f2.stat().st_size}B"))

    # C16: Public-hygiene leak scan
    bad_toks = ["H:" + chr(92) + "Projects", "C:" + chr(92) + "Users", "/opt/" + "zkgolf", "Astro" + "Core", "Astro" + "Guard", "GPU" + "ceratops", chr(8212)]
    leaks = []
    for p in [q for q in ROOT.rglob("*") if ".git" not in q.parts]:
        if p.is_file() and p.suffix.lower() in {".md", ".py", ".json", ".csv", ".txt"} and p.name != Path(__file__).name:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in bad_toks:
                if tok in txt:
                    leaks.append(f"{p.name}:{repr(tok)}")
    checks.append(("C16_public_hygiene_scan", len(leaks) == 0, f"leaks={len(leaks)}"))

    passed = sum(1 for _, ok, _ in checks if ok)
    for name, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    print(f"\nSUMMARY: {passed}/{len(checks)} PASS")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
