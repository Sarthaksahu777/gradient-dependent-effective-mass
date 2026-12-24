# Results

All statements below are restricted to the calculation in [`manuscript/main.tex`](../manuscript/main.tex). “Generic \(l\ge 2\)” means the open set of harmonics on which the constraint determinants used in [`manuscript/dirac.tex`](../manuscript/dirac.tex) are nonzero.

## Point particle

\[
U^\nu\nabla_\nu U^\mu=-(g^{\mu\nu}+U^\mu U^\nu)\nabla_\nu\ln F.
\]

For \(F>0\), the probe action equals \(-m_0\) times proper time of \(\tilde g_{\mu\nu}=F^2 g_{\mu\nu}\).

## Three scalar pairs

On the closed Einstein-static canonical-scalar plus irrotational-dust background, with \(\rho_d>0\), \(\kappa>0\), and \(B\neq 0\), a generic real scalar harmonic \(l\ge 2\) has

\[
N_{\mathrm{FC}}=2,\qquad N_{\mathrm{SC}}=4,\qquad \dim\Gamma_{\mathrm{red}}=6,\qquad N_{\mathrm{scalar}}=3.
\]

The uncoupled theory \(A=B=0\), which is canonical-scalar general relativity plus the same irrotational dust on the same background, has two scalar pairs. The \(B=0\) reduction also has two pairs when \(V\neq 0\). The extra pair is tied to nonzero \(B\) in this sector.

## Hamiltonian sign and spectrum

The reduced Hamiltonian at \(B\neq 0\) contains \(r p_\alpha^2\) with

\[
r=-\frac{D_0^2}{4\mu m_0 B\kappa^4}.
\]

\(B>0\) makes \(r<0\) for the positive background factors, so the quadratic Hamiltonian is unbounded below along \(p_\alpha\). \(B<0\) makes \(r>0\), and the term \(m_0\alpha p_\theta\) still leaves the quadratic form indefinite. The article states that an energy sign does not specify a growth rate.

The growth rates come from

\[
P(z)=(z-\tau_a)(z^2+4r V z-r H_0)-r J z,
\qquad z=\sigma^2,\qquad \tau_a=a^{-2}.
\]

Under the hypotheses of the three-pair count:

- At least one positive value of \(z\), hence a real growth rate, lies strictly below \(1/a\).
- If \(B<0\), there is exactly one further positive root, and the three roots satisfy \(z_1<0<z_2<\tau_a<z_3\). The spectrum is two real growth/decay pairs and one oscillatory pair. The rate above \(1/a\) is the feature absent from the uncoupled system.
- If \(B>0\), after the root in \((0,\tau_a)\) is removed, the other two roots are both negative, both positive, or complex conjugates. A complex pair produces a quartet of exponents with both oscillation and growth or decay. Repeated roots require an eigenvector check before polynomial-in-time growth is excluded.

## Spatial coupling and the baseline

Setting \(B=0\) in the quadratic Lagrangian gives a polynomial \(Q(z)\) with one root in \((0,\tau_a)\). For \(V<0\), which includes \(A=B=0\), the second root is negative. For \(V>0\) the second root exceeds \(\tau_a\). Therefore a single growing rate below \(1/a\) reproduces the uncoupled Einstein-static instability and does not diagnose the coupling.

For \(A>0\), \(V\) changes sign at \(k_l=(2\eta_s)^{-1/2}\), where \(\eta_s=\rho_d A\kappa^2/D_0^2\). The coefficient of \(p_\theta^2\) reverses there. The article does not treat the crossing as a smooth finite-frequency transition, because \(Q(z)\) loses degree at \(V=0\). For \(A\le 0\) that crossing is absent.

## Archived exponents

Counts reconstructed from the archived spectra and stored in [`manuscript/tables/counts.tex`](../manuscript/tables/counts.tex):

| Branch | Real pairs | Imaginary pairs | Quartets | Sets |
|---|---:|---:|---:|---:|
| \(B<0\) | 2 | 1 | 0 | 405 |
| \(B>0\) | 1 | 2 | 0 | 256 |
| \(B>0\) | 3 | 0 | 0 | 64 |
| \(B>0\) | 1 | 0 | 1 | 85 |
| \(B=0\) | 1 | 1 | 0 | 112 |
| \(B=0\) | 2 | 0 | 0 | 23 |

Figure 1 tracks both growth and oscillation on the negative-\(B\) slice with \(\hat A=0.1,\hat B=-0.01\). The rows sum to 945. Real pairs mean exponents that are real and come in growth/decay partners. Imaginary pairs are purely oscillatory. A quartet is four nonreal exponents with nonzero real parts. Figure 3 of the article plots the positive real rates for \(x=y=1\) at \((\hat A,\hat B)=(0,-0.01)\) and \((0.1,0)\), together with the uncoupled control.

### Polynomial consistency checks

As reported in [`manuscript/supplementary.tex`](../manuscript/supplementary.tex) (Section 6) and recorded in [`v0.5.1/final_audit/audit_machine_results.json`](../v0.5.1/final_audit/audit_machine_results.json), the two archived CSV files store 4,860 spectrum rows (810 nonzero-\(B\) sets: 405 with \(B<0\), 405 with \(B>0\)) and 540 comparison rows (135 \(B=0\) sets, four modes each), totaling 945 parameter sets.

Comparing the six eigenvalues \(\lambda_i\) of the linear flow matrix against the roots \(\hat\lambda_i\) of the analytic characteristic polynomial across all 810 nonzero-\(B\) sets yields:

| Metric | Definition | Maximum over 4,860 modes |
|---|---|---:|
| Unit-floor difference | \(\|\lambda_i-\hat\lambda_i\|/\max(1,\|\lambda_i\|)\) | \(8.1104\times10^{-11}\) |
| Strict relative difference | \(\|\lambda_i-\hat\lambda_i\|/\|\lambda_i\|\) | \(9.0677\times10^{-11}\) |

At the single rational point \((x,y,\hat A,\hat B,l)=(1,1,0,10^{-4},2)\), a separate 80-digit polynomial root check agrees with the double-precision matrix eigenvalues to a maximum absolute difference of \(1.4211\times10^{-13}\). That point check does not prove global numerical conditioning across the full grid.

The formal large-\(k_l\) balance \(z\sim (A/B)k_l^2\) is stated in the discussion. The article assigns it no established physical range.

Figure 2 and Article 6.4 give the harmonic bands for the prepared quadrupole example. The exact discriminant proof covers all integer harmonics from two onward. The numerical comparison uses the 99 levels in [harmonics.csv](../verification/run/harmonics.csv). See the [assessment](../COMPLETION.md) for nonlinear response and clock boundary evidence.
