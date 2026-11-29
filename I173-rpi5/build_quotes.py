#!/usr/bin/env python3
"""Write quotes.json. The quotes are typed here (raw strings, no JSON escaping); check_quotes.py verifies them.

usage: python3 -I build_quotes.py
`pages` are the PDF pages (v2 numbering of the arXiv PDF) found with `check_quotes.py --pages` and listed in PAGES.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGES = json.loads((HERE / "pages.json").read_text()) if (HERE / "pages.json").exists() else {}

R = []


def T(id, ver, topic, sec, loc, quote, words=None, label=None, rel=None, num=None, pages=None, nopdf=False):
    r = {"id": id, "kind": "tex", "ver": ver, "topic": topic, "sec": sec, "loc": loc, "quote": quote.strip()}
    if words is not None:
        r["words"] = words
    if label:
        r.update({"label": label, "rel": rel, "num": num})
    if nopdf:
        r["pdf"] = False  # math only: no TeX-free run to look for in the PDF text
    if pages:
        r["pages"] = pages
    elif id in PAGES:
        r["pages"] = PAGES[id]
    R.append(r)


def P(id, ver, topic, page, loc, quote):
    R.append({"id": id, "kind": "pdf", "ver": ver, "topic": topic, "page": page, "loc": loc, "quote": quote})


# ---- Abstract
T("A1", "v2", "Q1,Q2", "Abstract", "Abstract",
  r"We prove that all subcritical and all critical solutions possess one exponentially in time growing mode.",
  ["prove", "one exponentially in time growing mode"])
T("A2", "v2", "Q1,Q2", "Abstract", "Abstract",
  r"In the supercritical case we provide numerical evidence for the existence of a similar unstable mode.",
  ["numerical evidence", "similar unstable mode"])
T("A2v1", "v1", "Q1,Q2", "Abstract", "Abstract, v1",
  r"In the supercritical case we provide numerical evidence for the existence of a similar unstable mode, although we "
  r"observe that in this case the associated growth rate decreases with increasing charge.",
  ["numerical evidence", "similar unstable mode", "growth rate decreases with increasing charge"])
T("A3", "v2", "Q4", "Abstract", "Abstract",
  r"This family can be naturally divided into subcritical, critical and supercritical solutions depending on the sign "
  r"of the sum of the asymptotic masses.",
  ["sum of the asymptotic masses"])

# ---- I Introduction
T("I1", "v2", "Q1", "I", "I (uncharged wormholes of [GGS09a,b], context)",
  r"Each of these wormholes possesses a single unstable mode which causes the wormhole to collapse to a black hole or "
  r"to undergo a rapid expansion.",
  ["single unstable mode"])
T("I2", "v2", "Q1,Q3", "I", "I",
  r"In this case, we are not able to reduce the perturbation equations to a single wave equation with regular potential.",
  ["not able to reduce"])
T("I3", "v2", "Q1,Q2", "I", "I",
  r"The results indicate that these wormholes are linearly unstable as well, with the perturbations exhibiting an "
  r"exponential growth of the form $e^{\beta\tau}$ for large values of proper time $\tau$ at the throat, where "
  r"$\beta > 0$.",
  ["indicate", "linearly unstable as well"])
T("I4", "v2", "Q3", "I", "I",
  r"Interestingly, we find that if the charge is large enough, this exponential growth is accompanied with an "
  r"oscillating factor of the form $\cos(\omega\tau - \delta)$ for some frequency $\omega$ and phase $\delta$.",
  ["we find", "large enough"])
T("I5", "v2", "Q3", "I", "I",
  r"Finally, we show by a numerical matching algorithm that these asymptotic solutions correspond to eigenfunctions of "
  r"the spatial perturbation operator corresponding to a {\em complex} eigenvalue $-(\beta + i\omega)^2$.",
  ["numerical matching algorithm", "complex"])
T("I6", "v2", "Q4", "I", "I",
  r"Our results also indicate that the growth rate $\beta$ decreases monotonically when the charge increases, and for "
  r"the range of parameters used in our numerical simulations we observe that $\beta$ can be decreased by a factor of "
  r"more than $100$ when compared to the uncharged case.",
  ["indicate", "decreases monotonically", "more than $100$"])
T("I6v1", "v1", "Q4", "I", "I, v1",
  r"we observe that $\beta$ can be decreased by a factor of less than $1\%$",
  ["we observe", "less than $1\\%$"])
T("I7", "v2", "Q4", "I", "I",
  r"The phase space of solutions can naturally be divided into subcritical, critical and supercritical wormholes "
  r"depending on whether the sum of their asymptotic Arnowitt-Deser-Misner (ADM) masses is negative, zero or positive, "
  r"respectively.",
  ["negative, zero or positive"])

# ---- II masses and parameter range
T("II1", "v2", "Q4", "II", "II, after Eq. (17) region: parameter range (supercritical)",
  r"\mu < 1 \hbox{ and } \frac{\tan\left(\mu\frac{\pi}{2}\right)}{\mu} |\gamma_1| < 1 & \hbox{in the supercritical case}",
  None, "Eq:WormholeParamConstr1", "in", "Eq. (17)", pages=[3, 3], nopdf=True)
T("II2", "v2", "Q4", "II", "II",
  r"where we have set $\nu := \sqrt{\kappa_0(Q_e^2 + Q_m^2)/(2B^2)}$.", nopdf=True)
T("II3", "v2", "Q4", "II", "II",
  r"Since $\Lambda = \sqrt{\gamma_1^2 - \nu^2}$ the asymmetry parameter $\gamma_1$")
T("II4", "v2", "Q4", "II", "II, mass relations (unnumbered rows)",
  r"m_{+\infty} + m_{-\infty} &=& -2B\Lambda\sinh\left(\Lambda\frac{\pi}{2}\right),", nopdf=True)
T("II5", "v2", "Q4", "II", "II",
  r"From the second and third relations we see that in the subcritical case ($\Lambda > 0$) the two masses have "
  r"opposite signs and that their sum is negative.",
  ["negative"])
T("II6", "v2", "Q4", "II", "II",
  r"In the critical case ($\Lambda=0$) the sum of the two masses is zero,",
  ["zero"])
T("II7", "v2", "Q4", "II", "II",
  r"In the supercritical case ($\Lambda = i\mu$, $\mu > 0$), the sum of the two masses is positive,",
  ["positive"])

# ---- III derivation
T("III1", "v2", "Q3,Q4", "III.B", "III.B, before and after Eq. (35)",
  r"In the supercritical case, however, both master equations turn out to be singular, and so the constrained wave "
  r"system (\ref{Eq:ConstrainedPulsation}) has to be analyzed directly.",
  ["both master equations turn out to be singular"], "Eq:ConstrainedPulsation", "ref", "Eq. (35)")
T("III2", "v2", "Q3", "III.B", "III.B",
  r"In fact, we will show in the next section that in the latter case the operator ${\cal H}$ may have complex "
  r"eigenvalues, and so it cannot be written as a symmetric operator.",
  ["we will show", "may have complex eigenvalues"])
T("III3", "v2", "Q1,Q4", "III.D", "III.D",
  r"In fact, the potential $W$ is everywhere regular as long as the function $F$ does not have any zeroes. This turns "
  r"out to be the case for the critical and subcritical cases, see Lemma \ref{Lem:F} in the appendix.",
  ["critical and subcritical cases"], "Lem:F", "ref", "Lemma 2")

# ---- IV intro and IV.A, IV.B
T("IV0", "v2", "Q1,Q2", "IV", "IV, opening paragraph",
  r"In the first two cases, we show instability by proving that the master equation (\ref{Eq:MasterII}) which is "
  r"regular in those cases possesses precisely one exponentially in time growing mode. In the supercritical case, both "
  r"master equations are singular, and we analyze the stability by different means.",
  ["proving", "precisely one exponentially in time growing mode", "analyze the stability by different means"])
T("IVA1", "v2", "Q1,Q2", "IV.A", "IV.A",
  r"that it is the first excited bound state and so the operator $-\partial^2 + W$ possesses precisely one negative "
  r"eigenvalue $-\beta^2 < 0$ with eigenfunction $\chi_\beta$, corresponding to an exponentially growing mode of "
  r"(\ref{Eq:MasterII}) which is of the form",
  ["precisely one negative eigenvalue"])
T("IVA2", "v2", "Q1,Q2", "IV.A", "IV.A",
  r"this gives rise to a unique unstable mode for each subcritical wormhole. We conclude that all such wormholes are "
  r"unstable with respect to linear, spherically symmetric perturbations.",
  ["unique unstable mode", "We conclude"])
T("IVB1", "v2", "Q1,Q2", "IV.B", "IV.B",
  r"It then follows from the results in Ref. \cite{hApQ95} that there is a unique bound state with negative energy, as "
  r"in the subcritical case. Therefore, all critical wormholes are linearly unstable as well.",
  ["unique bound state", "Therefore"])
T("IVB2", "v2", "Q1", "IV.B", "IV.B (paper typo: 'two properties', three listed)",
  r"satisfy the following two properties for large enough $n$: (i) $f_n(-n) = 0$, (ii) $(f_n)_x(-n) \neq 0$, (iii) "
  r"$f_n$ has exactly one zero on the interval $x > n$.",
  ["two properties", "(iii)"])

# ---- IV.C numerical Cauchy evolution
T("IVC1", "v2", "Q1,Q2,Q3", "IV.C", "IV.C, first paragraph",
  r"For the supercritical case, $F$ has always two zeroes and both master equations are singular. Therefore, the "
  r"previous arguments cannot be used to establish the linear instability of the wormholes in this case. Short of an "
  r"analytic proof, we shall analyze the stability of supercritical wormholes by numerical means.",
  ["Short of an analytic proof", "numerical means"])
T("IVC2", "v2", "Q3", "IV.C", "IV.C, procedure item 3",
  r"We measure the amplitude of $u_1$ at the location of the throat.",
  ["amplitude of $u_1$"])
T("IVC3", "v2", "Q3", "IV.C", "IV.C, procedure item 4",
  r"We fit the resulting value of $u_1$ at the throat using the ansatz $A\cos(\omega\tau - \delta) e^{\beta\tau}$, "
  r"where $\tau$ is proper time at the throat, and determine in this way the growth rate $\beta$ of the perturbation "
  r"and the frequency of oscillation $\omega$ in case there is one.",
  ["ansatz", "in case there is one"])
T("IVC4", "v2", "Q3", "IV.C", "IV.C, after the procedure list",
  r"When the dimensionless charge $\nu$ is not too close to its limit value given by the constraint "
  r"(\ref{Eq:WormholeParamConstr1}), second-order accurate stencils show convergence and confident results. In the "
  r"case $\nu$ approaches its limit value, the results obtained from the second-order accurate stencils fail to show "
  r"convergence, and we use eighth-order accurate stencils in order to reduce the errors and work in the convergence "
  r"regime.",
  ["second-order", "eighth-order"], "Eq:WormholeParamConstr1", "ref", "Eq. (17)")
T("IVC5", "v2", "Q3,Q4", "IV.C", "IV.C, text on Fig. 1",
  r"In Fig. 1 we present our results for the reflection-symmetric case $\gamma_1=0$. For small values of $\nu$ the "
  r"perturbation grows exponentially and no oscillating mode shows up. However, there is a threshold of $\nu$ around "
  r"$\nu^* = 0.55$ above which the exponential growth is modulated by a harmonic component.",
  ["threshold", "0.55", "no oscillating mode"], "fig:fig1", "text", "Fig. 1")
T("IVC6", "v2", "Q4", "IV.C", "IV.C, text on Fig. 1",
  r"Also, we observe that the growth rate decreases to less than $1\%$ of the rate in the uncharged case as $\nu$ "
  r"increases from zero to $0.96$. Above $\nu = 0.96$ the functions in the evolution equations become stiff and our "
  r"numerical approach breaks down. In order to validate our results, we compare them with the results of the "
  r"matching method described below.",
  ["we observe", "less than $1\\%$", "breaks down"])
T("IVC7", "v2", "Q1,Q4", "IV.C", "IV.C, v2 only, on the three possibilities for beta as nu -> 1",
  r"An interesting question that arises from the plots in Fig. 1 is whether or not the growth rate $\beta$ may be zero "
  r"for some value of $\nu$ lying between $0.965$ and $1$, implying the existence of charged wormholes which are "
  r"stable with respect to linear radial perturbations. A different possibility is that $\beta$ stays positive for all "
  r"$0\leq \nu < 1$ and converges to zero for $\nu \to 1$, meaning that all supercritical wormholes are linearly "
  r"unstable, but the growth rate can be made arbitrarily small by adding a sufficient amount of charge. The third "
  r"possibility is that $\beta$ is bounded away from zero for all $0\leq \nu < 1$ in which case all supercritical "
  r"wormholes are linearly unstable as well.",
  ["stable with respect to linear radial perturbations", "arbitrarily small", "bounded away from zero"],
  "fig:fig1", "text", "Fig. 1")
T("IVC8", "v2", "Q1,Q4", "IV.C", "IV.C, v2 only",
  r"The answer to this question requires an analytic understanding of the behavior of $\beta$ as a function of $\nu$ "
  r"near one and lies beyond the scope of this paper.",
  ["beyond the scope of this paper"])
T("IVC9", "v2", "Q3,Q4", "IV.C", "Fig. 1 caption",
  r"Left panel: values of the frequency $\omega$ and growth rate $\beta$ of the perturbation for the "
  r"reflection-symmetric case $\gamma_1=0$ and several values for the dimensionless charge $\nu$ using three "
  r"different techniques. Each point in this plot corresponds to a given value of $\nu$. The results in this plot "
  r"indicate that the exponential growth rate decreases as the charge $\nu$ is increased. Right panel: the growth "
  r"rate $\beta$ versus $\nu$ for large values of $\nu$.",
  ["indicate", "three different techniques"], "fig:fig1", "in", "Fig. 1")
T("IVC10", "v2", "Q3,Q4", "IV.C", "IV.C, text on Fig. 2",
  r"In Fig. 2 we present results for the asymmetric case for different values of $\gamma_1 \ne 0$. The behavior we find "
  r"is similar to the massless case: for each $\gamma_1$ there is a threshold value for $\nu$ above which the "
  r"perturbation shows an oscillatory behavior while growing exponentially.",
  ["threshold", "oscillatory behavior"], "fig:fig2", "text", "Fig. 2")
T("IVC11", "v2", "Q3,Q4", "IV.C", "Fig. 2 caption",
  r"Values of the frequency and growth rate of the perturbation for different values for $\gamma_1$ and $\nu$. In this "
  r"case the allowed values of $\nu$ are restricted by the condition (\ref{Eq:WormholeParamConstr1}) for the "
  r"supercritical case. Similarly to the reflection-symmetric case there is a threshold between purely exponential "
  r"growth and exponential oscillating growth.",
  ["threshold", "purely exponential growth"], "fig:fig2", "in", "Fig. 2")

# ---- IV.D eigenvalue problem
T("IVD1", "v2", "Q3", "IV.D", "IV.D, first sentence",
  r"The numerical results from the Cauchy evolution suggest the existence of eigenmodes of the pulsation operator with "
  r"time-dependency $e^{(\beta + i\omega)t}$.",
  ["suggest"])
T("IVD2", "v2", "Q3", "IV.D", "IV.D, before Eq. (70)",
  r"We are looking for solutions of this equation with time-dependency $e^{(\beta + i\omega)t}$ which are everywhere "
  r"regular and vanish in the asymptotic regime $y \mapsto \pm \pi/2$.",
  ["time-dependency $e^{(\\beta + i\\omega)t}$"], "Eq:EigenvalueProblem", "before", "Eq. (70)")
T("IVD3", "v2", "Q3", "IV.D", "IV.D, after Eq. (70)",
  r"where $\Gamma = \beta + i\omega$. This equation has a regular singular point at the throat $c_y=0$. In the "
  r"reflection-symmetric case where $\gamma_1 = 0$ one finds",
  ["$\\Gamma = \\beta + i\\omega$"], "Eq:EigenvalueProblem", "after", "Eq. (70)")
T("IVD4", "v2", "Q3", "IV.D", "IV.D, before Eq. (71)",
  r"and we obtain a reflection-symmetric, local solution of the form",
  ["reflection-symmetric, local solution"], "Eq:LocalSolutionThroat", "before", "Eq. (71)")
T("IVD5", "v2", "Q3", "IV.D", "IV.D, last sentences",
  r"at some intermediate point $0 < y_1 < \pi/2$ by fine-tuning the complex eigenvalue $\Gamma$. The result is shown "
  r"in Fig. 1, and agrees very well (within $5\%$ of relative error) with the growth rate and oscillation frequency "
  r"found from the Cauchy evolution.",
  ["fine-tuning the complex eigenvalue", "agrees very well", "$5\\%$"], "fig:fig1", "text", "Fig. 1")

# ---- V conclusions
T("V1", "v2", "Q1,Q2", "V", "V, first paragraph",
  r"We show that in the first two cases all solutions are unstable with respect to linear spherically symmetric "
  r"perturbations. This is done by reducing the perturbation equation to a Sturm-Liouville problem and using standard "
  r"tools in Schr\"odinger operator theory.",
  ["We show"])
T("V2", "v2", "Q1,Q2,Q3", "V", "V, second paragraph",
  r"In the supercritical case we are not able to reduce the perturbation equations to a scalar equation which is "
  r"everywhere regular. We instead obtain a constrained wave system for two gauge-invariant quantities. We study this "
  r"system numerically as a Cauchy evolution problem based on a domain compactification scheme and observe the growth "
  r"of the perturbations at the wormhole throat.",
  ["numerically", "observe the growth"])
T("V3", "v2", "Q3,Q4", "V", "V, items i) and ii)",
  r"i) for small values of the dimensionless charge parameter $\nu$ the growth of the perturbation is exponential in "
  r"proper time, ii) there is a threshold $\nu^{*}$ in the value of the charge above which the exponential growth is "
  r"modulated by an oscillatory component, iii) the growth rate decreases when the value of the charge increases,",
  ["threshold", "growth rate decreases"])
T("V4", "v2", "Q4", "V", "V, item iv)",
  r"iv) as the value of the charge approaches its limiting value the functions in the evolution equations become stiff "
  r"and our numerical approach breaks down. However, we find consistent results up to values of $\nu = 0.96$. Within "
  r"this regime we can decrease the growth rate by a factor of more than $100$ compared to the uncharged case.",
  ["consistent results", "more than $100$"])
T("V4v1", "v1", "Q4", "V", "V, item iv), v1",
  r"Within this regime we can decrease the growth rate by a factor of less than $1\%$ compared to the uncharged case.",
  ["less than $1\\%$"])
T("V5", "v2", "Q3", "V", "V, matching result",
  r"To validate our numerical results we also analyzed the eigenvalues of the spatial operator in the perturbation "
  r"equation. Based on a matching method we find a real eigenvalue for $\nu < \nu^{*}$. Above that value the "
  r"eigenvalue acquires a nontrivial imaginary part, explaining the oscillatory behavior found in the Cauchy "
  r"evolution. The eigenvalues fit the growth rate and the oscillation frequency obtained with the Cauchy evolution "
  r"within an accuracy of $5\%$.",
  ["we find a real eigenvalue", "acquires a nontrivial imaginary part", "$5\\%$"])
T("V6", "v2", "Q3", "V", "V, matching result",
  r"The fact that we find complex eigenvalues provides an explanation for the inability to reduce the perturbation "
  r"equations to a Sturm-Liouville problem, for which all eigenvalues are necessarily real.",
  ["complex eigenvalues", "necessarily real"])
T("V7", "v2", "Q2", "V", "V, last paragraph",
  r"The fact that this mechanism does not seem to be able to stabilize the wormholes raises some doubts about the "
  r"success of other similar mechanisms, like adding angular momentum.",
  ["does not seem to be able to stabilize"])

# ---- Appendix
T("AP1", "v2", "Q1,Q4", "App.A", "Appendix A, Lemma 2",
  r"In the subcritical and critical cases, the function $F$ is strictly positive on the interval "
  r"$-\infty < x < +\infty$. In the supercritical case, $F$ has precisely two zeroes.",
  ["precisely two zeroes"], "Lem:F", "in", "Lemma 2")

# ---- [BGKKN25], I164-rpi5/src/2510.11406v2/main.tex
T("B1", "bg25", "Q4", "Results.", "[BGKKN25] v2, Results",
  r"This bifurcation is a novel result that has not been observed in \cite{Gonzalez:2009hn}.",
  ["novel result", "has not been observed in"])
T("B2", "bg25", "Q4", "Results.", "[BGKKN25] v2, Results",
  r"for small masses two purely imaginary modes exist, i.e., they have $\omega_R=0$.",
  ["two purely imaginary modes"])
T("B3", "bg25", "Q4", "Results.", "[BGKKN25] v2, Results",
  r"The more unstable mode (with a larger $\omega_I r_T$ value) then gets less unstable with increasing "
  r"$M/r_\text{T}$, while the unstable mode emerging from a zero mode becomes more unstable. Both modes then merge at "
  r"a critical value of the mass and charge.",
  ["emerging from a zero mode", "merge"])
T("B4", "bg25", "Q4", "Results.", "[BGKKN25] v2, Results",
  r"The instability continues beyond the bifurcation with two modes that possess the same imaginary part but opposite "
  r"real parts.",
  ["same imaginary part but opposite real parts"])

# ---- Figure text found only in the PDF (gnuplot labels inside the EPS figures)
for i, q in enumerate(["Evolution method 2nd order", "Evolution method 8th order", "ν=0.96", "small values of ν"]):
    P(f"F1-{i+1}", "v2", "Q3", 11, "Fig. 1 legend or annotation (PDF only)", q)
for i, q in enumerate(["ν approaching the bound in eq. (17)", "γ1=0.1", "γ1=0.2", "γ1=0.3", "γ1=0.4"]):
    P(f"F2-{i+1}", "v2", "Q3", 12, "Fig. 2 legend or annotation (PDF only)", q)

# ---- Absence records
PAPER_TERMS = ["two unstable", "two growing", "second unstable", "second growing", "two modes", "second mode",
               "purely imaginary", "imaginary eigenvalue", "bifurcat", "merge", "additional mode", "several modes",
               "number of"]
R.append({"id": "N1", "kind": "absent", "topic": "Q1,Q4", "vers": ["v1", "v2"], "scope": "paper",
          "loc": "whole paper, TeX and PDF text",
          "terms": PAPER_TERMS,
          "controls": [{"term": "complex eigenvalue", "sec": "I"},
                       {"term": "single unstable mode", "sec": "I"},
                       {"term": "unique unstable mode", "sec": "IV.A"},
                       {"term": "one exponentially in time growing mode", "sec": "Abstract"}]})
R.append({"id": "N2", "kind": "absent", "topic": "Q1,Q4", "vers": ["v1", "v2"], "scope": "sec",
          "secs": ["IV.C", "IV.D", "V"], "loc": "IV.C, IV.D and V (supercritical analysis and conclusions)",
          "terms": ["unique", "exactly one", "only one", "single", "precisely one", "one growing", "one unstable",
                    "one mode", "one exponentially", "more than one", "zero mode", "second mode", "second unstable"],
          "controls": [{"term": "unique unstable mode", "sec": "IV.A"},
                       {"term": "precisely one negative eigenvalue", "sec": "IV.A"},
                       {"term": "exactly one zero", "sec": "IV.B"},
                       {"term": "zero mode", "sec": "IV.A"}]})
R.append({"id": "N3", "kind": "absent", "topic": "Q3", "vers": ["v1", "v2"], "scope": "sec", "secs": ["IV.D"],
          "loc": "IV.D (matching): no Fig. 2 matching result",
          "terms": ["fig. 2"],
          "controls": [{"term": "fig. 1", "sec": "IV.D"}]})

OUT = {
    "doc": "I173-rpi5 quotes. Built by build_quotes.py; checked by check_quotes.py.",
    "external": {
        "bg25_tex": {"path": "../I164-rpi5/src/2510.11406v2/main.tex",
                     "sha256": "f9584b53ac0c9b6dcf89a9e120b0ce814a5d370359bf0188826b42a339057938"}
    },
    "records": R,
}
(HERE / "quotes.json").write_text(json.dumps(OUT, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"{len(R)} records")
