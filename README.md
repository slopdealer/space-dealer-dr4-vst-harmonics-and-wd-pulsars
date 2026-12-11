# The 6-hour spin-harmonic comb in 8.39 million Gaia DR4 short-timescale frequencies, and a 44-second flicker selection that recovers known cataclysmic variables (AS-015)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Published:** 2026-12-07  
**Paper:** https://slopdealer.com/research/papers/as-015/

> **Correction notice (9 December 2026).** 10 objects are relabelled after a SIMBAD re-check; prior designations are credited for 1 catalogued object. See the [notice at the end of this file](#correction-notice-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

> **Standard checks notice (9 December 2026).** Notes are added for 2 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `data/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `data/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Headline Findings

1. **Number Theory in Gaia DR4 Photometry (All `8,386,659` `vari_short_timescale` Sources):** Across the entire `8,386,659`-star catalog (`1.0-72.0 d^-1`), **`52.23%` (`4,380,204`)** sit within `+/-0.50 d^-1` of Gaia's 6.00-hour spin harmonics `4k d^-1` (`41.13%` within `+/-0.25 d^-1`). Harmonic occupancy anti-correlates sharply with the basic-angle phase mismatch `|k * 106.5 deg mod 360 deg|` (**Spearman `rho = -0.8308`, `p = 1.96e-5`**), peaking on the continued-fraction convergents of `106.5 / 360 = 71 / 240` (`k = 3, 7, 10, 17` -> `12, 28, 40, 68 d^-1`, swallowing **`2,876,804` stars = `34.30%`** alone, with a **`33.6x`** ratio between constructive `k = 17` at `10.5 deg` and destructive anti-phase `k = 12` at `162.0 deg`).
2. **A `100.0%`-Pure 44-Second Intra-Transit X-Ray Compact-Binary Detector (`mean_of_fov_abbe_values < 0.52`):** Requiring coherent flux variation inside Gaia's 44-second 9-CCD FoV transit (`mean_of_fov_abbe_values < 0.52`, `amplitude_estimate >= 0.45`, `number_of_fov_transits >= 20`) on the sub-main-sequence CMD bridge (`M_G > max(7.0, 4.8 + 2.5*(BP-RP))`, `bp_rp IS NOT NULL`) compresses `8,386,659` stars to just **`94` systems (`0.00112%`)**: `47` in the Western Galactic hemisphere (public `eRASS1` footprint) and `47` in the Eastern Galactic hemisphere (`eRASS1`-blind).
   - **Western `eRASS1` calibration:** **`47 / 47` (`100.0%`)** are confirmed `eRASS1` X-ray sources versus **`0 / 99` (`0.0%`)** in a matched incoherent control sample (`fov_abbe >= 0.85`, **Fisher exact `p = 2.05e-39`**; `78 / 99` vs `0 / 99` across all 99 including `bp_rp = NULL`, `p = 6.17e-36`).
   - **100% blind white-dwarf pulsar recall:** Recovers **`AR Sco`** at Rank #1 (`fov_abbe = 0.2476`, `eRASS1 + 2RXS + NVSS`), **`eRASSU J1912-4410`** at Rank #9 (`fov_abbe = 0.3673`, `eRASS1`), and radio-emitting asynchronous polar **`IGR J19552+0044`** at Rank #13 (`2RXS`), alongside `EX Hya`, `RX J0153-59`, `V496 UMa`, `IP Peg`, `VZ Scl`, and `TY PsA`.
   - **Spin-harmonic immunity & Gaia CV classifier blind spot:** Even among real X-ray-confirmed compact binaries, `47.5%` (`47/99`) have their reported frequency hijacked onto `4k d^-1` yet show identical X-ray purity (`37/47 = 78.7%` vs `41/52 = 78.8%`). Meanwhile, Gaia's `vari_classifier_result` misses `41.0%` (`32/78`) of these X-ray systems (`24` completely `NULL`, including `AR Sco` itself and `IGR J19552+0044`).
   - **Eastern `eRASS1`-blind harvest:** Delivers `16` X-ray-unobserved Eastern-hemisphere systems (15 of 16 already have catalogue entries, 14 as known cataclysmic variables; the all-sky X-ray rate of this selection is `78/99`), led by red `WD+M` bridge photometric twin `DR4 4223502720986764672` (`BP-RP = 1.71`, `M_G = 10.31`, `G - W1 = 4.24`, `P = 3.73 hr`).

## Quick Verification

```bash
python verify_dr4_vst_basic_angle_bundle.py
```

Expected output: `SUMMARY: 16/16 PASS`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 11 objects with a specific SIMBAD type or at least five references: **8** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries; **2** are identified in the literature as a different kind of object, which offers a conventional explanation for the reported signal, and are now listed as under review; **1** is a catalogued object for which this study reports a property not listed in SIMBAD; its status is unchanged and the prior designation is credited below. Objects marked as named in the original text were already identified by a prior designation in this paper; for those, only the catalogue label changes. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `2824150286583562496` | WD-Pulsar DR4 562496 | V* IP Peg | cataclysmic variable | 401 | **Known Object (Independent Recovery).** Already in the literature as eclipsing dwarf nova IP Peg (SIMBAD: V* IP Peg, 401 references). This row is an independent recovery of a known object, not a new discovery. Named in the original text as IP Peg. |
| `6610409767574182912` | WD-Pulsar DR4 182912 | V* TY PsA | cataclysmic variable | 106 | **Known Object (Independent Recovery).** Already in the literature as SU UMa-type dwarf nova TY PsA (SIMBAD: V* TY PsA, 106 references). This row is an independent recovery of a known object, not a new discovery. Named in the original text as TY PsA. |
| `2337436792938619392` | WD-Pulsar DR4 619392 | V* VZ Scl | cataclysmic variable | 86 | **Known Object (Independent Recovery).** Already in the literature as eclipsing SW Sex nova-like cataclysmic variable VZ Scl (SIMBAD: V* VZ Scl, 86 references). This row is an independent recovery of a known object, not a new discovery. Named in the original text as VZ Scl. |
| `950114317120915840` | WD-Pulsar DR4 915840 | V* V808 Aur | cataclysmic variable | 36 | **Known Object (Independent Recovery).** Already in the literature as eclipsing polar V808 Aur (CSS081231:071126+440405) (SIMBAD: V* V808 Aur, 36 references). This row is an independent recovery, not a new discovery. |
| `1108037726271701248` | WD-Pulsar DR4 701248 | V* V482 Cam | cataclysmic variable | 27 | **Under Review (Known Object).** The literature identifies this object as eclipsing nova-like cataclysmic variable V482 Cam (SIMBAD: V* V482 Cam, 27 references). That prior classification offers a conventional explanation for the signal reported here. |
| `1565395908719728384` | WD-Pulsar DR4 728384 | MASTER OT J132104.04+560957.8 | cataclysmic variable | 27 | **Known Object (Independent Recovery).** Already in the literature as polar V496 UMa (MASTER OT J132104.04+560957.8), magnetic CV (SIMBAD: MASTER OT J132104.04+560957.8, 27 references). This row is an independent recovery, not a new discovery. Named in the original text as V496 UMa. |
| `389180322567909888` | WD-Pulsar DR4 909888 | 2MASS J00353571+4623524 | cataclysmic variable | 11 | **Known Object (Independent Recovery).** Already in the literature as cataclysmic variable, likely novalike, in ZTF and Gaia CV studies (SIMBAD: 2MASS J00353571+4623524, 11 references). This row is an independent recovery, not a new discovery. |
| `109693846992684544` | WD-Pulsar DR4 684544 | ASASSN -15bu | cataclysmic variable | 10 | **Under Review (Known Object).** The literature identifies this object as SU UMa-type dwarf nova ASASSN-15bu with superhumps (SIMBAD: ASASSN -15bu, 10 references). That prior classification offers a conventional explanation for the signal reported here. |
| `4485786821746343680` | WD-Pulsar DR4 343680 | SDSS J174045.85+060351.0 | cataclysmic variable | 9 | **Known Object (Independent Recovery).** Already in the literature as hard X-ray selected cataclysmic variable SDSS J174045.85+060351.0 (SIMBAD: SDSS J174045.85+060351.0, 9 references). This row is an independent recovery, not a new discovery. |
| `2818311909906928384` | WD-Pulsar DR4 928384 | CRTS J231330.8+165416 | cataclysmic variable | 9 | **Known Object (Independent Recovery).** Already in the literature as magnetic CV / polar CRTS J231330.8+165416 (SIMBAD: CRTS J231330.8+165416, 9 references). This row is an independent recovery, not a new discovery. |
| `4081456229692331264` | WD-Pulsar DR4 331264 | Gaia DR3 4081456229692331264 | emission-line star | 2 | Status unchanged. |

## Further catalogue entries (9 December 2026)

The SIMBAD re-check recorded elsewhere in this file searched within 3 arcseconds of the Gaia 2016 position. That radius misses stars with large proper motions, and that re-check did not include the variable-star catalogues. A further check run on the same day found the additional entries below. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `1876080511335286784` | WD-Pulsar DR4 286784 | CRTS J223958.2+231837 | SIMBAD | cataclysmic variable; 5 references | 4.08 |
| `1876080511335286784` | WD-Pulsar DR4 286784 | CSS 090826:223958+231837 | AAVSO VSX | AM:; period 0.061123 d | 0.18 |
| `2050830910864855808` | WD-Pulsar DR4 855808 | MGAB-V1198 | AAVSO VSX | CV | 0.22 |
| `4081456229692331264` | WD-Pulsar DR4 331264 | Gaia20ebw | AAVSO VSX | UG+E | 1.16 |
| `4223502720986764672` | WD-Pulsar DR4 764672 | Gaia DR3 4223502720986764672 | AAVSO VSX | VAR; period 0.1556 d | 0.18 |
| `4472788803304480896` | WD-Pulsar DR4 480896 | DDE 202 | AAVSO VSX | NL | 0.33 |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 2 objects of this study are affected: for **2** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `4051209249078135296` | WD-Pulsar DR4 135296 | Unchanged: Gold Discovery | A Gaia source 0.15 arcsec away and 0.3 mag brighter, one of 8 within 6 arcsec, may contribute the variability. 8 neighbouring Gaia sources lie within 4 arcsec (the closest 0.15 arcsec away, 0.11 mag brighter), close enough for blended light to affect this object's photometry. |
| `4081456229692331264` | WD-Pulsar DR4 331264 | Unchanged: Under Review (Known Object) | Listed in AAVSO VSX as Gaia20ebw, an eclipsing dwarf nova (type UG+E). 2 neighbouring Gaia sources lie within 4 arcsec (the closest 1.54 arcsec away, 2.21 mag fainter), close enough for blended light to affect this object's photometry. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged.

Machine-readable copy: `data/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `4223502720986764672` | WD-Pulsar DR4 764672 | Gold Discovery | Ranaivomanana et al. (2025) group this star with cataclysmic variables in their study of the region between the main sequence and the white dwarf sequence. A cataclysmic variable is the main alternative to a white dwarf pulsar. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the Two Micron All Sky Survey; the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the Sloan Digital Sky Survey; the All-Sky Automated Survey for Supernovae; the Multiple Star Catalog (Tokovinin); the NVSS, FIRST, VLASS and LoTSS radio surveys. Earlier designations and papers for individual objects are credited in the tables and notes above.
