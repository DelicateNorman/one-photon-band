# One photon over a detuning band

[21-page note](proof.pdf) · [Markdown source](proof.md) · [Example certificate](case.json)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers. New question, with bounds for review. The exact small-decay minimax coefficient is unresolved. See §§2–3 for the admissible controls and how counting ends, §§5–9 for a duration-independent lower bound, §§10–15 for the optimum within one fixed-parameter sweep family.

## Reproduce the checks

Use Python 3 with assertions enabled. The first command uses only the standard library. The others used Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1. Run from this folder:

~~~sh
python3 -I certify.py case.json
python3 -I audit.py
python3 -I chirps.py
python3 -I cut.py
~~~

- **certify.py**: for one piecewise constant drive with rational data, encloses the worst error over the entire detuning interval using exact fractions and the analytic estimates of §§16–17. For the supplied file expect outward endpoints 450062210 and 528187211 in units of 1e-10. The checked claim is at most 3/50 at decay rate 1/200. This is a bound for a drive, not a lower bound on the optimum.
- **audit.py**: independently exponentiates three count blocks in complex coordinates. Compares five detunings, tests a 721-point grid, a dark wait and zero drive. Includes four expected rejections (bad peak, bad rate and two unsupported upper bounds). Intermediate printed endpoints in these rejection tests refer to the deliberately changed inputs.
- **chirps.py**: compares first-jump integration and a counting master equation for 14 finite sweeps, checks truncation against the coherent formula and compares 198 adiabatic risk integrals. Earlier integration tests motivated using 480 quadrature nodes. The last digits can vary with the numerical software.
- **cut.py**: tests the cut, the filtered drive and the complex amplitude estimate at resonance for two separated pulses with waits up to 80 lifetimes. This is a stress test of intermediate estimates, not a band certificate.

## Other rational inputs

Use a JSON object like [case.json](case.json). Each step is [duration, real part of v, imaginary part of v] in chronological order. Use strings for fractions or decimals and integers for whole numbers. Duration must be positive and the modulus of v at most 1/2. The decay rate gamma is strictly between zero and one. The interval count and Taylor degree must be positive integers. The checker exits unsuccessfully if its upper enclosure exceeds the claimed failure bound. A rejection can be inconclusive. See §17 for the effects of degree and grid size. The decimal approximation of the Taylor allowance in the display is informational only.

To typeset with Pandoc and TeX Live:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

[Development excerpts](development.jsonl) include selected public progress notes in Chinese, draft sections of the note and technical checks. [Checks alone](trace.jsonl) contain short output excerpts. They are partial records. The final note supersedes the drafts, including two equation-label layout fixes. Literature checks include counting, broadband inversion and exactly solvable pulses; they do not exclude unindexed work or other formulations.

Text and data: CC BY 4.0. Code: Apache-2.0.
