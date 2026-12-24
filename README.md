# Simultaneous failure of the Clunie–Sheil-Small coefficient-difference bound

**Letian Cheng · Research draft · 24 December 2026**

[Seven-page paper](output/pdf/paper.pdf) · [Short construction at the second coefficient](output/pdf/paper.pdf#page=7) · [LaTeX](paper.tex) · [Proof checks and literature](AUDIT.md)

The proof and the exposition were developed with OpenAI Codex. The results are proposed proofs, pending independent review. They have not been formalized in Lean.

## The question

Imagine a one-to-one map of a disk that stretches it into the plane along a slit. The analytic and coanalytic parts of a harmonic map give two lists of coefficients. Clunie and Sheil-Small asked in [1984, §7.2, p. 24](https://www.acadsci.fi/mathematica/Vol09/vol09pp003-025.pdf#page=22) whether the absolute difference of their magnitudes at position $n$ is at most $n$. They explicitly drew attention to the case $n=2$.

[Suman Das, Theorem 1.1](https://arxiv.org/abs/2610.07770) disproved the universal inequality in October 2026. His map violates it for all sufficiently large indices, with superlinear asymptotic growth. This manuscript asks whether the failure can start at the second coefficient and continue **without a single exception**.

## Results proposed here

Write $f=h+\overline g$ on the unit disk, with $h(z)=z+\sum_{n\ge2}a_nz^n$ and $g(z)=\sum_{n\ge2}b_nz^n$. We require a sense-preserving univalent map of maximal dilatation at most $K$.

* For any $K>1$ and any finite $N\ge2$, a single such map satisfies $b_2=\cdots=b_N=0$ and $|a_n|-|b_n|\ge(1+c)n$ for **all** $n\ge2$, for some $c>0$ depending on the construction.
* In each finite coefficient space of this class, the point belonging to the analytic Koebe map $z/(1-z)^2$ is interior. All the complex coordinates through degree $N$ can be varied independently near those of Koebe.
* A separate low-degree computation gives $b_2=0$ and $a_2=2+24t^2+O(t^3)$ for small positive $t$.

The finite number $N$ is chosen before the map. A single map with every coanalytic coefficient zero would be analytic and subject to the Bieberbach theorem. The two **individual** conjectured bounds on $|a_n|$ and $|b_n|$ are separate questions. The examples in Theorem 1 can be chosen to satisfy both strictly.

## Checking the work

The general proof is analytic. It requires no numerical optimization or unproved hypothesis. For a short entry point, read the graph lemma on page 2, the Fourier formula on page 3 and the explicit perturbation on page 7.

```text
python check.py
python sample.py
python build.py
```

The first command uses only the Python standard library. It computes the moment determinant and the gain in §7 using exact rational Laurent polynomials. The optional second command uses NumPy for an independent numerical integration of the same example. The build uses pdfLaTeX with the packages in the preamble, plus PyMuPDF, pypdf and ReportLab. It writes the paper to `output/pdf/paper.pdf`. None of these scripts certifies the analytic theorems.
