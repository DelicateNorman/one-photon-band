# Single-photon error under unknown detuning

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and partial results for review.

## 1. Count photons, including late ones

A laser pulse is to make an initially unexcited emitter radiate exactly one photon. The transition frequency is uncertain by as much as the maximum Rabi frequency, in either direction. The same pulse must work across this range.

An incomplete inversion can give no photon at all. A slower sweep can improve inversion but leaves time for an emission, a new excitation and a second emission. Waiting after inversion is harmless: the emitter can then decay only once. Thus neither a bound on pulse duration nor a bound on the total energy of the drive by itself quantifies the price of robustness.

Let $\gamma$ be the radiative decay rate in units of the maximum Rabi frequency. Write $\mathcal E(\gamma)$ for the smallest worst-case probability of a photon count other than one, understood as an infimum. We ask for the **sharp leading coefficient** at small $\gamma$.

For the model below we obtain the following bounds for review, using natural logarithms:
$$
\begin{aligned}
0.01330 &< C_-\le \liminf_{\gamma\downarrow0}
  \frac{\mathcal E(\gamma)}{\gamma\log(1/\gamma)}\\
 &\le \limsup_{\gamma\downarrow0}
  \frac{\mathcal E(\gamma)}{\gamma\log(1/\gamma)}
  \le C_+ <0.38424.
\end{aligned}
$$
The lower bound allows arbitrarily long drives, including dark intervals. The upper coefficient is sharp in a particular family of frequency sweeps. Whether other controls can improve it, and by how much, is the question.

\newpage

## 2. One open-loop drive for the whole band

Use time in inverse peak Rabi frequency units. Fix $0<\gamma<1$. Choose a finite $T>0$ and a measurable complex $v$ with
$$
              |v(t)|\le 1/2,\qquad v(t)=0\quad(t\notin[0,T]).
$$
The Rabi frequency magnitude is $2|v|$. Both $T$ and $v$ can depend on $\gamma$. Neither can depend on the detuning $\delta\in[-1,1]$ or on the emission record. Detuning is constant throughout an experiment. There is no bound on phase modulation, number of switches or waiting time.

In the basis $g=(1,0)^t,e=(0,1)^t$, the no-emission propagator $K_\delta(t,s)$ solves
$$
\frac{d}{dt}\binom{a}{b}=
\begin{pmatrix}
0&-\overline{v(t)}\\
v(t)&-\gamma/2-i\delta
\end{pmatrix}
\binom{a}{b},\qquad K_\delta(s,s)=I.                     \tag{1}
$$
Write $(a(t,s),b(t,s))^t=K_\delta(t,s)g$, suppressing $\delta$. These unnormalized amplitudes start from $g$ at $s$. In particular
$$
 \frac{d}{dt}(|a(t,s)|^2+|b(t,s)|^2)=-\gamma |b(t,s)|^2 .
$$
The squared norm gives the probability of no emission yet. At each emission reset to $g$ and continue with the same drive. Start at $g$ at time zero and count until full relaxation, including every spontaneous photon, excluding light from the classical drive. There is no other decay, dephasing, pumping or loss in collection.

The propagator exists by the integral equation for bounded measurable coefficients. It is invertible at finite times and a contraction for real $\delta$; the instantaneous conditional jump rate is at most $\gamma$.

\newpage

## 3. Exact objective and question

For a reset at $t$ let $h(t)=|a(T,t)|^2$. This is the probability of **no** further photon: the excited part at $T$ will decay eventually. The first jump during the pulse has density $\gamma |b(t,0)|^2$. If it occurs after $T$ there can be no second jump. Therefore, with $N$ the total count,
$$
\begin{aligned}
 F_\delta(v,T;\gamma)&=\Pr_\delta\{N\ne1\}\\
 &=|a(T,0)|^2+
 \gamma\int_0^T |b(t,0)|^2(1-h(t))\,dt .
\end{aligned} \tag{2}
$$
The two terms are respectively the probability of zero and the probability of at least two. Equation (2) includes arbitrarily many possible re-excitations without truncating a series in $\gamma T$.

Define
$$
 \mathcal E(\gamma)=\inf_{T,v}\ \sup_{|\delta|\le1}F_\delta(v,T;\gamma),
 \qquad L=\log(1/\gamma).                                     \tag{3}
$$
**Question.** Determine the two exact numbers
$$
 \liminf_{\gamma\downarrow0}\frac{\mathcal E(\gamma)}{\gamma L},
 \qquad
 \limsup_{\gamma\downarrow0}\frac{\mathcal E(\gamma)}{\gamma L}.
$$
In particular, do they agree? An independent limiting characterization giving certified upper and lower bounds to any requested precision would also determine the numbers. Restating the vanishing-rate optimization or extrapolating numerical optima at a few rates would not.

There is no cost for waiting or collecting the output. A claim for controls of bounded complexity, real controls, sweeps alone or a finite training set of detunings needs a further argument before it applies to (3).

\newpage

## 4. Bounds offered for review

Set
$$
 r_0=2-\sqrt3,\qquad D_*=2+2\sqrt2,\qquad
 \omega_*=\frac2\pi\arctan(1/2).
$$
The constants on the first page are
$$
 C_-=\frac{\omega_*(1-r_0/4)^2}{4D_*},\qquad
 C_+=\frac{\sqrt2+1}{2\pi}.                                  \tag{4}
$$

**Lower bound (§§5–9).** Suppose a drive has small count error throughout the band. At resonance, condition on no emission and measure the squared magnitude of the normalized optical coherence. After at most one auxiliary restart its time integral is controlled by the count error divided by $\gamma$. The restart is used only in the estimate. No feedback is supplied to the physical emitter.

The same drive must also suppress the final ground amplitude over a real interval. Continuing the detuning to a point below that interval gives a lower bound on the energy of an exponentially filtered drive. A differential identity for the resonant trajectory links this energy to the preceding coherence integral. This is where the peak bound enters.

**Upper bound (§§10–15).** A truncated hyperbolic secant pulse with a frequency sweep has two contributions to its error. We use an exact coherent transition formula for the missed emission and an integrated adiabatic estimate for repeated emissions. Optimizing their leading balance in the specified family gives $C_+$.

**Checks (§§16–20).** We describe how to verify finite-rate upper bounds uniformly in detuning, give a rational example and compare independent photon-count calculations. These checks do not certify optimality. Section 21 discusses related work.

\newpage

## 5. A cut selected by the first emission

Write $\epsilon=\sup_{|\delta|\le1} F_\delta$. Work first at $\delta=0$. Put
$$
 Z(t)=|a(t,0)|^2+|b(t,0)|^2,\quad
 p(t)=|b(t,0)|^2/Z(t),\quad d\mu=-dZ=\gamma Zp\,dt.
$$
Fix $0<c<1$ and assume $\epsilon<c$. If $Z$ reaches $1-c$, stop at its first such time for purposes of choosing a cut. The $\mu$-mass up to this time is $c$. By (2) there exists $s$ in that interval with
$$
                   1-h(s)\le\epsilon/c.                      \tag{5}
$$
Indeed the $\mu$-integral of $1-h$ is at most $\epsilon$. If $Z$ never reaches $1-c$, use $s=T$ and omit the second interval below. In both cases $Z\ge1-c$ on $[0,s]$.

On $[0,s]$ use the original normalized no-emission column $\psi=K_0(t,0)g/\sqrt Z$. On $(s,T]$ use the normalized column starting afresh in $g$ at $s$. In each interval put
$$
 p=|\psi_e|^2,\quad w=\psi_e\overline{\psi_g},\quad d=1-2p,\qquad
 |w|^2=p(1-p),\quad d^2+4|w|^2=1 .
$$
Only $p$ on the first interval is used in the formula for $\mu$. We will bound the cost
$$
                         W^2=\int_0^T |w|^2\,dt .
$$
The cut is needed because a long wait with the system excited may reduce the original survival probability almost to zero. Dividing by that probability on the whole interval would give no useful uniform bound.

\newpage

## 6. The cost is paid out of count error

Write $\epsilon_0=|a(T,0)|^2$ and $\epsilon_2=\int(1-h)d\mu$ at resonance, so $\epsilon_0+\epsilon_2\le\epsilon$. For $t\le s$, set $R=g^\dagger K_0(T,t)$. Then $R^\dagger R\le I$, $|Rg|^2=h$ and $|R\psi|^2=\epsilon_0/Z$. Split $g^\dagger\psi$ using $I=R^\dagger R+(I-R^\dagger R)$. Cauchy–Schwarz in the second positive form gives
$$
                    \sqrt{1-p}\le\sqrt{\epsilon_0/Z}+\sqrt{1-h}.
$$
Using the triangle inequality in $L^2(d\mu)$ and $\mu[0,s]\le c$,
$$
\begin{aligned}
 \left(\gamma\int_0^s |w|^2dt\right)^{1/2}
 &=\left(\int_0^s (1-p)\,d\mu/Z\right)^{1/2}\\
 &\le\sqrt{\epsilon_0}\,\frac{\sqrt c}{1-c}
           +\sqrt{\epsilon_2}\,\frac1{\sqrt{1-c}} .
\end{aligned}
$$
This gives a squared bound $\epsilon/(1-c)^2$ by Cauchy–Schwarz. In fact $\int_0^s Z^{-2}d\mu=1/Z(s)-1\le c/(1-c)$. With this sharper value the squared bound is $\epsilon(1+c)/(1-c)$.

On the second interval the new squared norm is nonincreasing with final value at least $h(s)$. Its total decrease is at most $\epsilon/c$. Thus by (5)
$$
 \gamma\int_s^T |w|^2dt\le\gamma\int_s^T p\,dt
                     \le \frac{\epsilon}{c-\epsilon}.
$$
Adding, and taking $c=\sqrt2-1$, gives
$$
                 \gamma W^2\le (D_*+O(\epsilon))\epsilon.       \tag{6}
$$

\newpage

## 7. From coherence to a filtered drive

On each interval, direct differentiation at resonance yields
$$
 w'=d(v-\gamma w/2),\qquad
 d'=-4\operatorname{Re}(v\bar w)+2\gamma |w|^2 .
$$
Consequently $v=(dw)'+f$ there, where $dw$ denotes a product and
$$
 f=4|w|^2v+4\operatorname{Re}(v\bar w)w
               +\tfrac{\gamma}{2}(d^2-4|w|^2)w .
$$
By $|v|\le1/2$ we have $|f|\le(4|w|+\gamma/2)|w|$. Since $|w|\le1/2$,
$$
 |dw|^2+\tfrac14|f|^2
 \le [1-4|w|^2+(2|w|+\gamma/4)^2]|w|^2
 \le (1+\gamma/4)^2 |w|^2 .                                    \tag{7}
$$
Let $K$ denote convolution on the line with $e^{-2t}\mathbf1_{t\ge0}$. For $u,f$ in $L^2$, Plancherel and Cauchy–Schwarz give
$$
 \|K(u'+f)\|_2^2
 =\int_{\mathbb R}\frac{|i\xi\widehat u+\widehat f|^2}{4+\xi^2}d\xi
 \le\|u\|_2^2+\tfrac14\|f\|_2^2
$$
using the unitary Fourier transform. Extend $u=dw$ and $f$ by zero. The distributional derivative adds no atom at zero; a jump at an interior cut contributes at most $1/2$ in magnitude, hence at most $1/4$ in filtered norm. The endpoint atom at $T$ has no effect before $T$. Thus
$$
               \|Kv\|_{2,[0,T]}\le (1+\gamma/4)W+1/4.          \tag{8}
$$

\newpage

## 8. Looking below the detuning interval

Let $A(z)$ be the ground amplitude $a(T,0)$ for (1) with complex detuning $z$ and the **original** initial condition. It is entire by the iterated integral series on each finite time interval. For $\operatorname{Im}z\le0$ the derivative of squared norm is $-(\gamma-2\operatorname{Im}z)|b|^2$, hence $|A|\le1$. For real $|\delta|\le1$, (2) gives $|A(\delta)|^2\le\epsilon$.

Set $\eta=2-\gamma/2$. The harmonic measure of the interval at $-i\eta$ gives
$$
 -\log |A(-i\eta)|^2\ \ge\
 \omega_\eta\log(1/\epsilon),\qquad
 \omega_\eta=\int_{-1}^1\frac{\eta\,dx}{\pi(x^2+\eta^2)}
             =\frac{2}{\pi}\arctan(1/\eta).                   \tag{9}
$$
For example map the disk to the lower half-plane by $z=-i\eta(1+\zeta)/(1-\zeta)$. Apply the submean inequality to $\log(|A(z)|^2+\rho)$ on circles centered at zero in the disk. Take their radii to one by bounded convergence for $\rho>0$. The boundary has the indicated Cauchy density. Use the two bounds above and send $\rho$ to zero.

For this complex detuning the excited amplitude has damping exactly $2$. The quotient $q=b/a$ satisfies
$$
              q'=v-2q+\bar v q^2,\qquad q(0)=0 .                \tag{10}
$$
The disk $|q|\le r_0$ is invariant: the outward radial derivative at radius $r$ is at most $(1+r^2)/2-2r$, vanishing as a bound at $r_0$. Scalar comparison applies also for measurable drives. The bounded solution reconstructs $a=\exp(-\int_0^t\bar v q)$ and $b=qa$ by uniqueness. In particular $A(-i\eta)\ne0$, ruling out $\epsilon=0$.

\newpage

## 9. Uniformity in the duration

By (10), $q=Kv+K(\bar v q^2)$ on the time interval. The convolution has $L^2$ norm at most $1/2$, by its kernel's $L^1$ norm. The pointwise estimate $|\bar v q^2|\le r_0 |q|/2$ therefore gives
$$
 (1-r_0/4)\|q\|_{2,[0,T]}
      \le \|Kv\|_{2,[0,T]} \le (1+\gamma/4)W+1/4 .
$$
The squared norm at this complex detuning has logarithmic derivative $-4|q|^2/(1+|q|^2)$. Since its final value is $|A(-i\eta)|^2(1+|q(T)|^2)$,
$$
 -\log |A(-i\eta)|^2=
 4\int_0^T\frac{|q|^2}{1+|q|^2}\,dt+\log(1+|q(T)|^2).
$$
Combining (6), (8) and (9),
$$
\begin{aligned}
 \omega_\eta \log(1/\epsilon)
 &\le \frac4{(1-r_0/4)^2}
       \left[(1+\gamma/4)\sqrt{(D_*+O(\epsilon))\epsilon/\gamma}
                   +1/4\right]^2\\
 &\quad+\log(1+r_0^2).
\end{aligned} \tag{11}
$$
No constant in this estimate depends on the shape or duration of the drive.

Take drives with $\epsilon<\mathcal E(\gamma)+\gamma$. The construction below implies $\epsilon=O(\gamma L)$, so $\log(1/\epsilon)\ge L-O(\log L)$. Divide (11) by $L$. The cross term is $O(L^{-1/2})$ and $\omega_\eta\to\omega_*$. The additive $\gamma$ in the choice of drives costs only $1/L$ in the ratio. This proves the lower bound (4) without assuming existence of any optimal control.

\newpage

## 10. A solvable sweep with a finite cutoff

Take **fixed** $\beta>1,\ \alpha>0$ and let
$$
 \tau=\alpha L,\quad T=2\tau L,\quad s=t/\tau-L,\quad
 v(t)=\tfrac12\operatorname{sech}s\,
        \exp(i\beta\tau\log\cosh s),\qquad -L\le s\le L.          \tag{12}
$$
The drive vanishes outside this interval. Multiplying the excited component by $\exp(-i\beta\tau\log\cosh s)$ makes the coupling real and replaces $\delta$ by $\Delta=\delta+\beta\tanh s$. This phase change preserves all count probabilities, including for a reset.

First drop damping and extend the pulse to the whole line in $s$. With initial ground state at $-\infty$, let $P_\infty$ be the final probability of **remaining in the ground state**. The Demkov–Kunike formula in this convention is
$$
 P_\infty(\delta)=
 \frac{\cosh(\pi\tau\delta)+\cosh(\pi\tau\sqrt{\beta^2-1})}
      {\cosh(\pi\tau\delta)+\cosh(\pi\tau\beta)} .              \tag{13}
$$
This solvable pulse is standard [1]. We derive (13) on the next page to specify the factors of two and the role of the static offset.

It increases with $|\delta|$, since the constant in the denominator exceeds the one in the numerator. Put
$$
        \lambda_\beta=\pi(\beta-\max\{1,\sqrt{\beta^2-1}\})>0 .
$$
There exist positive constants depending only on $\beta$ such that, as $\gamma$ tends to zero,
$$
      \sup_{|\delta|\le1}P_\infty(\delta)
         =P_\infty(1)\asymp e^{-\lambda_\beta\tau}
         =\gamma^{\alpha\lambda_\beta}.                         \tag{14}
$$
The equality of the two numerator exponents at $\beta=\sqrt2$ does not change this order.

\newpage

## 11. Coherent survival probability

In the rotating frame just described, eliminate the excited amplitude from the undamped equation, with primes now denoting $s$ derivatives:
$$
 a''+[\tanh s+i\tau(\delta+\beta\tanh s)]a'
             +\tfrac14\tau^2\operatorname{sech}^2s\,a=0 .
$$
For $x=(1+\tanh s)/2$, $x'=2x(1-x)$. This becomes
$$
 x(1-x)a_{xx}+[C-(1+A+B)x]a_x-ABa=0,
$$
where, locally to this section,
$$
 A,B=-\tfrac{i\tau}{2}(\beta\pm\sqrt{\beta^2-1}),
 \qquad C=\tfrac12[1+i\tau(\delta-\beta)] .
$$
The solution ${}_2F_1(A,B;C;x)$ tends to one at the left endpoint. Its bounded $x$ derivative there implies that the corresponding excited amplitude $-2a'/(\tau\operatorname{sech}s)$ tends to zero. Unitarity gives uniqueness with these asymptotic data.

Since $\operatorname{Re}(C-A-B)=1/2$, Gauss summation gives
$$
 a(+\infty)=\frac{\Gamma(C)\Gamma(C-A-B)}
                  {\Gamma(C-A)\Gamma(C-B)} .
$$
The two numerator arguments are $1/2+i\tau(\delta\pm\beta)/2$ as a pair. Those below have $\sqrt{\beta^2-1}$ in place of $\beta$. Using $|\Gamma(1/2+iu)|^2=\pi/\cosh(\pi u)$ and the product formula for two hyperbolic cosines gives (13). See [2] for the two special function identities.

Only the coherent comparison system is continued to infinite pulse length here. In (3) the pulse at each positive $\gamma$ has the finite duration in (12).

\newpage

## 12. Returning to the counting experiment

Use the undamped propagator $U$ on the **truncated** interval and set $p_0(t)=|\langle e,U(t,0)g\rangle|^2$. Constants in this and the next sections may depend on fixed $\alpha,\beta$ but are uniform in the detuning band.

Removing the two tails changes the undamped ground amplitude by $O(\tau e^{-L})$: in the interaction picture for the diagonal part, the norm of the remaining generator is $\tau\operatorname{sech}s/2$ in the $s$ clock. The diagonal evolution alone fixes the ground component. Also $\|K_\delta(t,u)-U(t,u)\|\le\gamma(t-u)/2$ by variation of constants and contraction. Consequently, with
$$
      m_*=\sup_\delta \sqrt{P_\infty(\delta)},\qquad
      E_0=\tau e^{-L}+\gamma T,
$$
where the supremum is over the band, the probability of zero photons is
$$
 |a(T,0)|^2=P_\infty(\delta)+O(m_*E_0+E_0^2)
                       =P_\infty(\delta)+o(\gamma L).
$$
Indeed $E_0=O(\gamma L^2)$ and $m_*=O(\gamma^{\alpha\lambda_\beta/2})$.

For the second term of (2), the row $g^\dagger U(T,0)$ differs by $O(m_*+\tau e^{-L})$ from a phase times $e^\dagger$, by unitarity. Apply it to $U(t,0)^\dagger g$. The squared modulus of the latter vector's excited entry is $p_0(t)$: the two off-diagonal entries of a two by two unitary have equal modulus. Thus
$$
 h(t)=p_0(t)+O(m_*+E_0),\qquad
 |b(t,0)|^2=p_0(t)+O(\gamma T).
$$
Since $\gamma T(m_*+E_0)=o(\gamma L)$, we obtain
$$
 F_\delta=P_\infty(\delta)+\gamma\int_0^T p_0(1-p_0)\,dt
                                      +o(\gamma L).           \tag{15}
$$

\newpage

## 13. An integrated adiabatic estimate

In the undamped frame of §10 a constant phase change on $e$ gives a real symmetric Hamiltonian with diagonal $0,\Delta$ and off-diagonal $\operatorname{sech}s/2$. Its gap
$$
       G(s)=\sqrt{\operatorname{sech}^2 s+(\delta+\beta\tanh s)^2}
$$
has a uniform positive lower bound. Indeed put $z=\tanh s$ and use compactness on $[-1,1]^2$ in $z,\delta$; at $z=\pm1$ the detuning has magnitude at least $\beta-1$.

Choose the instantaneous eigenstate tending to $g$ at $-\infty$. The basis rotation rate $\kappa$ is, up to sign, half the derivative of the argument of $\Delta+i\operatorname{sech}s$. In particular $|\kappa|+|\kappa'|\le C\operatorname{sech}s$, by differentiating and using the gap bound. At $-L$ the undesired eigenstate amplitude is $O(e^{-L})$.

After removing dynamical phases, the undesired amplitude has derivative $\pm\kappa e^{i\tau\Phi}u$, with $|\Phi'|=G$, where the desired amplitude $u$ satisfies $|u|\le1$ and $|u'|\le|\kappa|$. Integrate by parts using $(e^{i\tau\Phi})'=i\tau\Phi'e^{i\tau\Phi}$. The boundary values of $\kappa u/\Phi'$ and the integral of its absolute derivative are bounded uniformly, since $G'$ is bounded. Thus the undesired amplitude is $O(1/\tau+e^{-L})$ throughout the interval.

The difference in the two rank-one projectors, actual and adiabatic, has operator norm equal to the magnitude of this undesired amplitude. Write $w_0,w_{\rm ad}$ for their off-diagonal coherences in the same frame. Then
$$
 |w_0-w_{\rm ad}|=O(1/\tau),\qquad
 |w_{\rm ad}|=\frac{\operatorname{sech}s}{2G(s)} .             \tag{16}
$$

\newpage

## 14. Where is the largest cost?

A uniform $O(1/\tau)$ error in population times an interval of length $2L$ would not suffice. Instead $p_0(1-p_0)=|w_0|^2$, and $\int_{\mathbb R}|w_{\rm ad}|\,ds$ is uniformly bounded. By (16),
$$
 \int_{-L}^L \big||w_0|^2-|w_{\rm ad}|^2\big|\,ds
           \le O(1/\tau)+O(L/\tau^2)=o(1).
$$
Both omitted adiabatic tails together cost $O(e^{-2L})$. Equations (15)–(16) now give, uniformly,
$$
 F_\delta=P_\infty(\delta)+\gamma\tau I_\beta(\delta)+o(\gamma L),
 \qquad I_\beta(\delta)=\int_{\mathbb R}|w_{\rm ad}|^2\,ds.    \tag{17}
$$
For evaluation, use the shift $s_0$ with $\tanh s_0=\delta/\beta$. Then
$$
\begin{aligned}
 4I_\beta(\delta)
 &=\int_{-1}^1\frac{dz}{1-z^2+(\delta+\beta z)^2}\\
 &=\int_{\mathbb R}\frac{ds}{1+(\delta\cosh s+\beta\sinh s)^2}\\
 &=\int_{\mathbb R}\frac{ds}{1+(\beta^2-\delta^2)\sinh^2(s+s_0)}\\
 &=2\int_0^1\frac{dy}{1+(\beta^2-1-\delta^2)y^2}.
\end{aligned}
$$
Here $z=\tanh s$ and $y=\tanh(s+s_0)$ before using symmetry. The last denominator stays positive also for $\beta<\sqrt2$.

This cost increases with $|\delta|$, just as (13) does. Thus both leading contributions have their worst values at the band edges. The statement is asymptotic and does not require a finite-$\gamma$ maximizer to be exactly at an endpoint.

\newpage

## 15. Optimal constants within (12)

If $\alpha\lambda_\beta<1$, (14) and (17) give a divergent worst error divided by $\gamma L$. For $\alpha\lambda_\beta\ge1$ the limit equals $\alpha I_\beta(1)$, even at equality since the missed probability there is $O(\gamma)$. At each $\beta$ the best choice is $\alpha=1/\lambda_\beta$.

For $1<\beta\le\sqrt2$, $I_\beta(1)$ decreases while $\lambda_\beta$ increases. For $\beta>\sqrt2$, put $x=\sqrt{\beta^2-2}$, $\theta=\arctan x$, $A=\sqrt{1+\cos^2\theta}$. Then
$$
 \frac{2\pi I_\beta(1)}{\lambda_\beta}
 =(\sqrt{2+x^2}+\sqrt{1+x^2})\frac{\arctan x}{x}
 =\frac{\theta(1+A)}{\sin\theta}.
$$
This is strictly increasing. By logarithmic differentiation the required inequality is
$$
 \frac{\tan\theta}{\theta}>1+\frac{\sin^2\theta}{A(A+1)} .
$$
Since $A(A+1)\ge3-2\sin^2\theta$, it suffices that
$$
          \arctan x<\frac{x(3+x^2)}{3+2x^2}.
$$
The right side minus the left vanishes at zero and has derivative
$$
        \frac{x^4(2x^2+1)}{(1+x^2)(3+2x^2)^2}>0
$$
for $x>0$. Hence the best fixed parameters are $\beta=\sqrt2$ and $\alpha=(\sqrt2+1)/\pi$. Here $I_\beta(1)=1/2$ and the coefficient is $C_+$ in (4).

The minimization does not cover parameters depending on $\gamma$, different pulse shapes or concatenations. It proves an upper bound on (3), not a matching lower bound.

\newpage

## 16. Certifying one finite pulse

To compare candidate controls there is a separate finite-rate problem: how can we rule out a larger error hiding between sampled detunings? Here is a method using only rational operations for a piecewise constant pulse. It does not require the adiabatic approximation.

Let $\rho_0,\rho_1$ be the unnormalized density matrices for exactly zero and one emissions so far. Initially they are $gg^\dagger,0$. Put $J=ge^\dagger$ and denote the matrix in (1) by $M$. The equations are
$$
\begin{aligned}
 \dot\rho_0&=M\rho_0+\rho_0 M^\dagger,\\
 \dot\rho_1&=M\rho_1+\rho_1 M^\dagger+\gamma J\rho_0J^\dagger.
\end{aligned}                                                   \tag{18}
$$
The last term transfers population after a first jump. Paths leaving the one-count block are discarded. The final probability of exactly one photon is
$$
                      [\rho_0(T)]_{ee}+[\rho_1(T)]_{gg}.
$$
Indeed one further photon will be emitted by each excited component left at $T$. This expression also follows by propagating the source term of the second equation and comparing with (2).

On Hermitian pairs use the sum of the two trace norms. The propagator is positive: this follows by solving the first equation by conjugation and using the positive source term in the second. On positive inputs the total trace decreases at rate $\gamma[\rho_1]_{ee}$. Decomposing any Hermitian input into positive and negative parts therefore gives norm contraction, also for subintervals. The readout for exactly one photon has dual norm at most one.

The script **certify.py** stores each block by its two populations and the real and imaginary parts of its lower left entry. In particular no complex floating-point arithmetic is needed.

\newpage

## 17. Two independent error allowances

For a constant segment of duration $t$ write $\mathcal L$ for the generator in (18). Its Hamiltonian part is a commutator with eigenvalue spread $\sqrt{\delta^2+4|v|^2}\le\sqrt2$. Subtracting the spectral midpoint from the Hamiltonian bounds the commutator norm by the spread. The anticommutator loss and the jump transfer each cost at most $\gamma$ in the indicated norm. Hence $\|\mathcal L\|\le B=2+2\gamma$.

Applying the exponential Taylor polynomial through degree $n$ to an approximate input $Y$ adds at most
$$
                        \|Y\|\frac{(tB)^{n+1}}{(n+1)!}           \tag{19}
$$
to the norm error, by the integral remainder with the exact contraction. The previous error propagates by that same exact contraction, so the bounds add over segments. We bound $\|Y\|$ by summing the absolute values of its real coordinates, counting the coherence coordinates twice. This follows by splitting the matrices into diagonal terms and real and imaginary off-diagonal terms.

The detuning derivative of the generator is a blockwise commutator with a projection, times $-i$, of norm at most one. The second derivative of the generator vanishes. Differentiating the evolution twice inserts two such commutators separated by contractions, integrated over the ordered time triangle and multiplied by two. Hence
$$
                      |\partial_\delta^2 F_\delta|\le T^2 .
$$
For $M_b$ equal subintervals of $[-1,1]$, the linear interpolation error is at most $T^2/(2M_b^2)$ by the second derivative bound. The maximum of the grid upper bounds plus this allowance controls the full band. The largest grid lower bound is a lower bound on the worst error **for that pulse**.

For a fixed finite step pulse with rational data the two allowances can be made arbitrarily small by increasing the degree and grid size.

\newpage

## 18. Rational example and negative controls

As an example at $\gamma=1/200$, use nine segments each of duration one. In order, the first five complex amplitudes, multiplied by $10^4$, are
$$
\begin{gathered}
 -3603-3466i,\quad 531+4971i,\quad 1385+4804i,\\
 4619+1912i,\quad 5000.
\end{gathered}
$$
Append the first four in reverse order without conjugating them. These numbers specify a candidate finite pulse, unrelated to the proof of (14). The peak constraint is checked on the rational inputs.

With $M_b=72$, $n=26$, **case.json** gives the following outward-rounded enclosure for this drive:
$$
            0.0450062210\le \max_{|\delta|\le1}F_\delta
                                \le 0.0528187211 .
$$
The interpolation allowance is $1/128$. The largest accumulated Taylor error bound is approximately $2.37\cdot10^{-19}$. In particular the file's claimed upper bound $3/50$ holds on the whole band.

For a separate numerical check, **audit.py** uses complex matrix exponentials with a third, overflow block that retains paths with two or more photons. At 721 equally spaced detunings the largest numerical error probability was $0.0450062210966$ to the digits shown. At five test detunings we also appended a dark interval of duration 50 and checked equality within $3\cdot10^{-13}$, as required by the collection convention.

The script tests rejection of an excessive drive, a zero decay rate, a claimed failure at most $9/10$ with no drive and an insufficient certificate for $1/100$ on the nine-segment pulse. Only the rational calculation proves the stated enclosure. A rejected upper certificate alone does not prove its target false.

\newpage

## 19. Numerical comparison for smooth sweeps

The file **chirps.py** integrates (1) in both directions, forward for the prepared column and backward for the final ground row. It evaluates the integral in (2) by 480-point Gauss–Legendre quadrature. A separate forward integration propagates the zero, one and overflow count blocks. For the overflow block include both transfers from the one-count block and returns to the overflow block itself.

For $\beta=\sqrt2$, $\alpha=(\sqrt2+1)/\pi$, the following values at $\delta=1$ are numerical. The last column is the absolute difference of the two evaluations of the **unscaled** failure probability.

$$
\begin{array}{r|ccc}
L & F_1/(\gamma L) & \Pr_1(N\ge2)/(\gamma L)&
 \text{difference}\\ \hline
 6&0.6738676&0.3616224&5.4\cdot10^{-14}\\
10&0.5769087&0.3793928&6.9\cdot10^{-15}\\
14&0.5253905&0.3820772&1.7\cdot10^{-14}\\
18&0.4941129&0.3829758&1.7\cdot10^{-15}
\end{array}
$$

The relatively large difference between the two probability columns is expected. At these parameters (13) gives $P_\infty(1)\sim 2\gamma$; division by $\gamma L$ leaves a term of order $2/L$. It would be misleading to identify the total at $L=18$ with the limiting coefficient.

In 14 runs including two other sweep parameters, the two count evaluations differed by less than $6\cdot10^{-14}$ in absolute probability. The direct $z$ quadrature and the closed form of the $y$ integral in §14 agreed within $6\cdot10^{-16}$ in 198 tests, including both signs of $\beta^2-1-\delta^2$. None of these numerical observations is used to prove (4).

\newpage

## 20. Long waits and possible ways to close the gap

As a stress test for §§5–9, **cut.py** takes a resonant square pulse $v=1/2$ of duration $\pi$, a dark wait of length $a/\gamma$, then a small complex pulse $v=0.31-0.32i$ of duration $0.12$. It checks two rates $0.01,0.001$ and $a=0.05,0.58,5,80$. Unlike an appended wait in §18, the middle wait can change the statistics.

The script computes the resonance error from segment exponentials and quadrature. In these examples either the initial survival mass stays high or the first point where $Z=1-c$ already obeys (5). The proof needs only some point up to that time. The script compares the cost bound in §6 using the resonance error alone, the filtered energy computed by exact segment formulas in floating point, and the estimate of the loss at the complex argument. All eight numerical cases passed, including durations exceeding 80 lifetimes. This exercises the estimates, not any claim that these pulses perform well over the band.

**What is missing?** Inequality (11) uses information about repeated emission at only one real detuning. A sharp lower bound might need the coherence costs at many real detunings simultaneously. For example a pulse could have a small cost at the center while making a slow passage through the edge of the interval. Conversely the sweep in (12) accepts a nonuniform cost over the band and does not try to equalize it.

A solution by a limiting control problem should justify both directions: that no admissible sequence escapes the limiting lower bound, even with $\gamma T$ large, and that the proposed value can be approached by actual finite pulses uniformly over the continuum. The certificate in §17 can test a proposed pulse at any one rational decay rate. It supplies neither of these asymptotic arguments.

\newpage

## 21. Related results and scope

We found the following closely related work, but did not find the minimax question (3) or its sharp small-rate coefficient stated there. This is a newly posed question. The bounds in this note are supplied for review.

1. E. S. Kyoseva and N. V. Vitanov, [Coherent pulsed excitation of degenerate multistate systems: Exact analytic solutions](https://arxiv.org/abs/0802.4254v1), Table I. The Demkov–Kunike row gives the coherent survival amplitude for the sweep used here.

2. NIST Digital Library of Mathematical Functions, [Gauss summation, 15.4.20](https://dlmf.nist.gov/15.4.E20) and [gamma modulus, 5.4.4](https://dlmf.nist.gov/5.4.E4).

3. K. A. Fischer et al., [Pulsed Rabi oscillations in quantum two-level systems: beyond the Area Theorem](https://arxiv.org/abs/1708.05444v4). See the trajectory treatment of re-excitation and the short-pulse approximation, especially Eqs. (9) and (22). The lower bound here cannot assume short pulses.

4. Q. Miao and Y. Zheng, [Single-photon emission of two-level system via rapid adiabatic passage](https://doi.org/10.1038/srep32827). Full text checked via [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5013415/fullTextXML). Their generating-function calculation, Table 1 and sections on control error and spectral diffusion address a particular modulation scheme.

5. A. Ramachandran et al., [Robust Parallel Laser Driving of Quantum Dots for Multiplexing of Quantum Light Sources](https://arxiv.org/abs/2311.16982v1). Broadband inversion of an ensemble motivates a common drive; the count objective can also penalize very efficient inversion if a photon has already escaped.

6. J. Lindkvist and G. Johansson, [Scattering of coherent pulses on a two-level system – single-photon generation](https://arxiv.org/abs/1401.3707v2), §§4–6. The probabilities there concern scattering and collection in specified transmission lines. Our idealized counter collects every spontaneous emission.

