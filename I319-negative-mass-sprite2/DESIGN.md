## Design (written and saved before #313's members were read; frozen)

Saved to `~/out319/DESIGN.md` on 2026-12-24 (that file's modification time is the record), before `settled_mass_route5.md`, `settled_mass_route5.py`, its output, `I313-mac`, #320's and #342's notes and raw folders were opened. Their file names were
seen in directory listings; no content. One search of the repository for "rms" listed code lines of `settled_mass_fourth.py` (#306), among them a post hoc print of the rank correlation of the rms with \|quantity\| "over X, Y, Z, T";
its output file and note were not opened, and no value from it was read. Everything below was fixed from the 22 training members only.

### What FITQ's quantity is

`rms(fit)` in #283's control FITQ and #305's post hoc table: the rms residual of #225's fit of M₊ − M₋ at five radii (1.25, 1.5, 2, 3, 4 r_th) to the static member (r_th, s_th), with s_th the only free parameter
(`throat_locus.fit_asym`, called from `settled_mass_b.member_rows`). FITQ reads the largest value among the stored profile slices (every 0.5 in t) within 0.5 of the departure time t_dep (ε = 1e-3, #266's `member_at`).
The reader is `settled_mass_route4.rms_at`, imported. The 22 training members are those of #305's post hoc table (B0, B0.025, B0.05, B0.1, B0.125; e7, e9, e10, e11, e12; W1–W3; C1–C3; N1–N3; X1–X3) at h = 0.005,
read by the same loaders (`m.load266`, `r.load_point`, `r.read_point`).

### The quantity and its form (frozen)

For each stored slice i within the window of t_dep: κ_i = |ṙ_th(t_i)| |γ₁,i|, with ṙ_th = dr_th/dτ of the pair's mean (#267's `speed_at`, at the slice's own t_i) and γ₁,i the slice's fitted γ₁ (the pair's mean profile).
S_i = the rms over the five radii of the residual of M₊ + M₋ (the sum, which the fit of the difference does not use) against the static member (r_th,i, s_th,i) of `throat_locus.member_M`. Then

    rms_pred = max over the slices i of the window of  q_i,    q_i = sqrt( (c₁ κ_i)² + (c₂ S_i)² ).

The first term is the throat's speed times the asymmetry: the static family is mirror symmetric at γ₁ = 0, so a departure from it that is odd in the sides carries one power of γ₁, and a drifting throat is the departure that the
fit sees. The second is a profile mismatch of the symmetric part (a pulse remnant in the outer radii). Reading: "state at departure" means the slices the reader itself takes the maximum over.

**Parameters, fitted on the 21 asymmetric training members** (|γ₁| > 1e-3; B0 is the symmetric member and is kept apart, see below), minimizing Σ (ln rms_pred − ln rms)² over the members:
**(c₁, c₂) = (0.8485, 0.02167)**. Frozen. They are not refitted for the verdict on #313's members or any later member.

### How the form was chosen (development, training members only; `analyze` prints the table)

Before the design I looked at the 22 members' slices (scratch scripts in the raw folder's `dev/`). What the exploration showed: rms/(|ṙ_th| γ₁) is 0.7 to 2 at 20 of the 21 asymmetric members, so |ṙ_th| γ₁ alone sets the scale
(one parameter, in-sample factors up to 4.2, X1 the outlier). X1's slice at t = 13.0 has a residual that changes sign between r = 3 and 4 r_th (an outgoing remnant), which a speed does not carry. The sum's residual S tracks it.
Forms tried, with the largest factor max(pred/obs, obs/pred) in sample and leaving one member out (LOO), all on the 21:

| form | c | in sample | LOO |
|---|---|---|---|
| c₁ κ | (1.041) | 4.18 (X1) | 4.49 (X1) |
| **hypot(c₁ κ, c₂ S)** | (0.8485, 0.02167) | **1.81 (W3)** | **2.21 (X1)** |
| c₁ κ + c₂ S | (0.7549, 0.01234) | 1.93 (X1) | 2.94 (X1) |
| hypot(c₁ κ, c₂ S γ₁) | (1.025, 0.1787) | 4.12 (X1) | 4.49 (X1) |
| hypot(c₁ κ, c₂ S/γ₁) | (0.959, 1.17e-4) | 2.86 (X1) | 5.33 (B0.025) |
| c₁ S | (0.0606) | 9.53 (e12) | 10.67 (e12) |

The rule that picked the bold row: the smallest LOO factor, ties to fewer parameters. About ten other variants were tried in scratch before this table (the speed read a lag earlier, signed combinations with r̈_th, γ̇₁ or r_th − 1, windows of ṙ_th over the
previous 1 to 4 time units, a floor); none had a smaller LOO factor than the bold row at two parameters, and the ones with three parameters were not adopted. The selection is on the 21, so the in-sample factor of the bold row is not a test.

### The rule

- **Factor** f = max(pred/obs, obs/pred) of the predicted and the stored rms (`rms_at`). **Within the factor 1.5** means f ≤ 1.5.
- **Acceptance (the issue's).** The quantity predicts the rms of all 25 members within 1.5, with its form fixed before #313's members were read. Read as: the 21 asymmetric training members in sample, and #313's three
  members (Y1–Y3) blind, each f ≤ 1.5, with (c₁, c₂) as frozen. **B0 is outside the form's domain**: γ₁ = 0, M₊ = M₋ by mirror symmetry (*proved*, #213), the form gives ≈ 6e-8 and the stored rms is 3.6e-9, a roundoff floor.
  It is counted in the 25 and reported as a miss of the form (f ≈ 17). So the literal "all 25" cannot be met by this form, and the verdict is stated on the 24 asymmetric members and, separately, on the 25.
- **Known before any blind read: the in-sample acceptance is not met.** At the frozen (c₁, c₂) the factors at the training members are 1.81 (W3), 1.62 (W2), 1.57 (X1), 1.51 (B0.1) and at most 1.44 elsewhere (17 of 21 within 1.5).
  The threshold is not moved. What the blind members test is whether the form carries to a route it was not fitted on.
- **Blind (#313, Y1–Y3):** each f ≤ 1.5; no refit enters the verdict. A refit over the 24 is reported as a description (post hoc) if it is shown at all.
- **Post hoc, stated before reading them:** #320's route (`settled_mass_route_speed.md`, raw `I320-win`) and #342's blind route (raw `I342-mac`) were run after the issue's 25 members. Their members are scored with the frozen form
  in their own rows, f reported, nothing gated. No parameter is refitted on them for those rows.

### Controls, each able to fail (`python3 fitq_rms.py analyze`; `--mutate=NAME` runs one mutation, exit 1 when a check fires)

| check | what | bar | gating |
|---|---|---|---|
| RD | the reader reproduces #305's printed rms at all 22 members (the table of `settled_mass_route4_output.txt`) | relative 1e-2 | yes |
| CFG | the refit over the 21 equals the frozen (c₁, c₂) | relative 1e-3 | yes |
| TIN | in sample, the frozen form is within 2.0 at the 21 (a descriptive bar, from the development spread 1.81; not the issue's) | 2.0 | yes |
| TLO | leave one member out, refit on 20, predict the 21st | 2.5 | yes |
| PLP | 8 planted members whose rms follows the frozen law, through the same readers; recovered | 1.02 | yes |
| PLR | the fit on the planted members returns the planted (c₁, c₂) | relative 2e-2 | yes |
| PLRD | the planted γ₁ and ṙ_th at t_dep are read back (member_at, speed_at) | 1e-3 | yes |
| PLF | a planted law of another quantity (0.02 \|r_th − 1\|) must be flagged: at least one of 8 members outside 1.5 | fires | yes |
| PLS | the frozen law × 1.6 must be flagged on all 8 | fires | yes |
| ACC-TRAIN | acceptance, training part: the 21 within 1.5 in sample | 1.5 | yes (expected to fail) |
| B0 | the symmetric member against the law | 1.5 | post hoc (expected to fail) |

The planted members are synthetic runs in the formats of the stored ones: a pair locus whose r_th(τ) is quadratic with the planted speed and acceleration and whose odd part grows as 1e-3 r_th e^{t − 13} (so
`member_at` finds t_dep = 13.0 by the same code), and stored slices every 0.5 in t whose profile is the exact static member plus a perturbation of the difference (orthogonal to ∂ΔM/∂s_th, so the fit's s_th does not move)
and of the sum, with amplitudes set so that `fit_asym` itself returns the planted rms. The eight members span γ₁ = 0.003 to 0.075, ṙ_th = −2.7e-3 to +1.0e-3 with both signs of r̈_th, and S = 2e-5 to 6e-3.
PLF is a case where the form must fail; PLS shows the rule sees a factor 1.6.

Mutations, with the checks each newly fires (those that fail without a mutation, ACC-TRAIN and B0, are excluded); the sets were computed on the development runs (raw `dev/mut_*.log`) before being written here:

| mutation | what it breaks | fires |
|---|---|---|
| `time_shift` | ṙ_th read 1.0 later than the slice | CFG, PLP, PLR, PLS, TIN, TLO |
| `exp_off` | \|ṙ_th\| γ₁² (exponent off by one) | CFG, PLP, PLR, TIN |
| `no_gamma` | \|ṙ_th\| alone | CFG, PLP, PLR, TIN, TLO |
| `drop_S` | c₂ = 0 | CFG, PLP, PLR, TIN, TLO |
| `first_row` | the reader takes the first slice of the window, not the largest rms | CFG, PLP, PLR, PLS, RD, TIN, TLO |
| `win_wide` | the predictor's window 1.0 instead of 0.5 | CFG, PLP, PLR, PLS, TIN |
| `c_freeze` | the frozen c₂ doubled | CFG, TIN |
| `plant_c1` | the planted law uses 1.3 c₁ | PLP, PLR |
| `pf_same` | the "other law" plant follows the frozen law, so PLF must stop firing | PLF |

`python3 fitq_rms.py mutations --raw=<negative-mass-raw>` runs each as its own process and checks the exit code (non-zero) and the set (equal to the declared one).

### Stage 2, declared now, run only after this section is saved

Checks added after #313's members are read (the code is added to `fitq_rms.py` only then): RD313 (the reader reproduces the rms printed in #313's output of record, 1e-2), BLIND (Y1–Y3 each f ≤ 1.5; gating), ACC-24 (the 21 and Y1–Y3 within
1.5; gating), ACC-25 (the same with B0 counted; post hoc, expected to fail), and one post hoc row per member of #320 and #342. Mutation sets for these are computed after the read and are marked as such.
