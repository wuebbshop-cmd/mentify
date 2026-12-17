## 1. Foundational Concepts, Definitions, and Axioms

Arc length is the distance accumulated while a point traces a specified portion of a curve. Its definition depends on the route and the endpoints, not merely on an equation that happens to contain that curve. A self-intersecting curve can have distinct paths between the same endpoints; a closed curve can be traversed once or several times; a loop can be measured by one branch or by its whole boundary. The first mathematical decision is therefore to identify the exact trace whose length is required.

For a continuous curve on a compact interval, take a partition of the parameter interval and join successive curve points by straight chords. The sum of the chord lengths is a polygonal approximation. The curve is rectifiable when these sums have a finite supremum over all finite partitions. For a regular smooth curve, refining the partition makes the chord sum approach the integral of local speed. This viewpoint explains why length is not generally the distance between endpoints: the endpoint chord is only one polygonal approximation with a single segment and misses intermediate changes in direction.

For a graph \(y=f(x)\) with \(f\) continuously differentiable on \([a,b]\), the arc length is

$$
S=\int_a^b \sqrt{1+[f'(x)]^2}\,dx.
$$

The local element \(ds\) satisfies \(ds^2=dx^2+dy^2\). Since \(dy=f'(x)\,dx\), division by \(dx^2\) gives the graph integrand. This derivation is local, so the endpoint limits must correspond to the particular graph portion being traced. The formula assumes a single-valued graph on that interval; it does not automatically include additional branches of an implicit equation.

A parametric curve \(x=x(t), y=y(t)\) on \([t_1,t_2]\) has length

$$
S=\int_{t_1}^{t_2}\sqrt{[x'(t)]^2+[y'(t)]^2}\,dt.
$$

The integrand is the Euclidean norm of the velocity vector. It is nonnegative, so increasing \(t\) accumulates length regardless of whether \(x\) or \(y\) increases or decreases. A regular parameterization has nonzero velocity. If velocity vanishes at isolated points, the formula can remain valid when the speed is integrable, but local regularity should be examined and the interval may need to be split.

For a polar curve \(r=r(\theta)\), the length between angular bounds \(\alpha\) and \(\beta\) is

$$
S=\int_\alpha^\beta \sqrt{r(\theta)^2+[r'(\theta)]^2}\,d\theta.
$$

The infinitesimal radial movement is \(dr\), and the transverse movement is \(r\,d\theta\). They are orthogonal to first order, yielding \(ds^2=dr^2+r^2d\theta^2\). Substituting \(dr=r'(\theta)d\theta\) produces the formula. Its validity is not restricted to increasing radius; \(r'\) is squared. The polar description and angle range must nevertheless trace the intended arc exactly.

The three formulas express one geometric metric in different coordinates. The graph version treats \(x\) as the independent variable, the parametric version retains both coordinate rates, and the polar version uses radius and angle. If the curve can be written in more than one form, each correct setup gives the same length. The best form is the one that describes the requested arc simply and makes the speed integral manageable, not the one that looks most familiar in isolation.

Orientation and repetition are distinct. Reversing the direction along the same arc changes velocity signs but not speed, so the geometric length is unchanged. Reversing the integration limits without changing the integral's sign convention would make a definite integral negative; length requires increasing bounds or an absolute orientation factor. A parameterization that traverses the same geometric segment twice accumulates twice the length. Thus the parameter interval is part of the mathematical data.

The units provide a useful structural check. Coordinate differentials have length units, and each formula integrates a local length against a dimensionless ratio or a parameter differential carrying the appropriate units. If all spatial coordinates are uniformly scaled by \(c>0\), every chord and every arc length scales by \(c\). An expression proportional to the square of a sole length scale is inconsistent with length. This dimensional behavior is independent of the coordinate representation.

The distinction between an equation and a parameterized trace deserves precision. The equation \(x^2+y^2=a^2\) describes a circle as a set. A parameterization specifies how a point travels over that set. A regular parameterization that covers the circle once gives its circumference; one that covers it twice yields twice that value when integrated over the longer parameter interval. Conversely, an incomplete interval may describe only an arc. Arc length is therefore a property of a curve segment with a specified multiplicity of tracing, while the length of a geometric set conventionally counts each point along the set once.

The chord-sum definition also clarifies the role of refinement. When a partition is refined by inserting a point on one chord, the two replacement chords have total length at least that of the old chord, by the triangle inequality. Thus polygonal lengths do not decrease under refinement. For smooth curves they converge to the integral value as the mesh tends to zero. This monotonicity explains why an inscribed polygon often underestimates a smooth arc, but it does not license a fixed numerical error estimate without additional information about curvature or partition spacing.

The local differential relation \(ds^2=dx^2+dy^2\) is a statement about the Euclidean metric in the plane. It does not assert that a finite curved arc is a right triangle. It says that at a smooth point, the tangent displacement has horizontal and vertical components whose squared magnitudes add. Integrating the magnitude of that tangent displacement accumulates length. The same metric can be expressed in another coordinate system, but the components and the differential variable change together.

For example, the polar metric \(ds^2=dr^2+r^2d\theta^2\) can be checked by the Cartesian identities \(x=r\cos\theta\) and \(y=r\sin\theta\). Differentiating gives \(dx=\cos\theta\,dr-r\sin\theta\,d\theta\) and \(dy=\sin\theta\,dr+r\cos\theta\,d\theta\). Squaring and adding cancels the mixed terms and leaves \(dr^2+r^2d\theta^2\). This independent check verifies that the radial and angular components are orthogonal and that the angular scale factor is the radius.

## 2. Theorems, Lemmas, and Analytical Properties

**Graph arc-length theorem.** If \(f\in C^1([a,b])\), then the length of its graph over the interval is

$$
S=\int_a^b\sqrt{1+[f'(x)]^2}\,dx.
$$

The integrand is continuous and at least one, so the integral is finite and \(S\geq b-a\). Equality holds precisely when \(f'\) is zero throughout the interval, which makes the graph horizontal. More generally, the length is at least the absolute vertical change and at least the Euclidean chord between endpoints. These lower bounds follow from the triangle inequality applied to partitions or directly from the local speed.

**Parametric arc-length theorem.** If \(x,y\in C^1([t_1,t_2])\), the traced curve has length

$$
S=\int_{t_1}^{t_2}\sqrt{[x'(t)]^2+[y'(t)]^2}\,dt.
$$

When the speed is continuous, the integral is finite. If the curve is piecewise continuously differentiable, add the integrals over its smooth pieces. An isolated zero of speed does not by itself invalidate the formula, but it may mark a cusp, reversal, or pause. The behavior of the parameterized point on either side should be checked to determine whether the interval traces the intended geometry once.

**Polar arc-length theorem.** For a differentiable radial function on an angular interval, the polar length is

$$
S=\int_\alpha^\beta\sqrt{r^2+[r'(\theta)]^2}\,d\theta.
$$

The integrand is nonnegative. If \(r\) is constant and positive, the formula reduces to the circular-arc result \(r(\beta-\alpha)\) for \(\beta\geq\alpha\). If the radius changes, the extra radial movement increases or preserves the local speed relative to pure angular travel. The value depends on the interval: a full turn and multiple turns have different lengths even if the radius function is periodic.

**Reparameterization invariance.** Suppose a regular curve is parameterized by \(t\), and a differentiable one-to-one change \(t=\phi(u)\) traverses the same arc. Then

$$
\frac{dx}{du}=x'(t)\phi'(u),\qquad \frac{dy}{du}=y'(t)\phi'(u).
$$

The new speed is the old speed multiplied by \(|\phi'(u)|\). Since \(dt=\phi'(u)\,du\), changing variables in the integral cancels the parameter-rate factor with the differential, using oriented limits or absolute values consistently. Thus speed accumulation depends on the geometric trace, not on how quickly the parameter moves along it. A non-injective change that repeats part of the trace is not a one-to-one reparameterization and must count the repeated movement.

**Additivity.** If \(c\) is an intermediate parameter or coordinate value within an arc, then \(S[a,b]=S[a,c]+S[c,b]\) when the same branch is followed and the integrals exist. This permits piecewise evaluation across a corner, cusp, vertical tangent, or symmetry point. For an improper endpoint, interpret the relevant portion as a limit of truncated integrals. A finite result establishes finite length there; divergence establishes infinite length for that description of the trace.

**Symmetry.** A Euclidean isometry such as reflection or rotation preserves distances. If it maps one portion of a curve onto another, the corresponding portions have equal lengths. This gives a rigorous basis for doubling a symmetric half-loop or multiplying a quarter-circle by four. The symmetry must map the specific intervals or branches onto one another. A symmetry of the overall equation does not justify a multiplier if the requested segment is not the full collection of symmetric pieces.

**Coordinate consistency.** If a graph \(y=f(x)\) is parameterized by \(x=t\), then \(x'=1\), \(y'=f'(t)\), and the parametric formula becomes the graph formula. If \(x'(t)\neq0\), the chain rule gives \(dy/dx=y'(t)/x'(t)\). Substituting into the graph integrand and using \(dx=x'(t)\,dt\) recovers the parametric speed, accounting for \(|x'|\) if \(x\) decreases. This equivalence is a useful diagnostic for missing absolute values or incorrect derivatives.

The formula's hypotheses matter at endpoints and singular points. A continuous graph with an unbounded derivative may still have finite length if the resulting speed is integrable. For instance, a square-root singularity proportional to \(x^{-1/2}\) near zero is integrable, whereas a \(1/x\) singularity is not. A derivative that is undefined at one endpoint therefore calls for an improper-integral test rather than an automatic conclusion. If a curve is represented by multiple graph branches, each branch must be handled separately.

The speed gives more information than the total length alone. In a parameterized motion, integrating speed over any subinterval gives the distance travelled on that subarc. If the speed is bounded above by \(M\), then the length over an interval of parameter width \(h\) is at most \(Mh\). If the speed is bounded below by \(m>0\), the length is at least \(mh\). These simple estimates can bracket an integral or verify that a very short parameter interval cannot produce an implausibly large displacement unless the speed becomes large.

For a graph, \(\sqrt{1+(f')^2}\geq1\), so \(S\geq b-a\). It is also true that \(S\geq |f(b)-f(a)|\), because the curve must cover its net vertical displacement. The stronger endpoint-chord bound follows from Euclidean distance:

$$
S\geq\sqrt{(b-a)^2+[f(b)-f(a)]^2}.
$$

Equality with this chord occurs for a straight segment joining the endpoints without retracing. These bounds are not usually tight enough to find the answer, but they are particularly effective at catching a missing symmetry factor or a wrong endpoint.

## 3. Formal Proofs, Derivations, and Methods

Let \(f\in C^1([a,b])\), and choose a partition \(a=x_0<x_1<\cdots<x_n=b\). On the \(i\)-th subinterval, the chord length is

$$
\Delta s_i=\sqrt{(\Delta x_i)^2+(\Delta y_i)^2}
=\Delta x_i\sqrt{1+\left(\frac{\Delta y_i}{\Delta x_i}\right)^2}.
$$

By the mean value theorem, for some \(\xi_i\in(x_{i-1},x_i)\), the secant slope equals \(f'(\xi_i)\). Therefore the polygonal sum is

$$
\sum_{i=1}^{n}\Delta x_i\sqrt{1+[f'(\xi_i)]^2}.
$$

As the mesh of the partition tends to zero, these sums are Riemann sums for the continuous function \(\sqrt{1+[f'(x)]^2}\). Their limit is the graph-length integral. For a \(C^1\) graph, the chordal approximations converge to this value; the same reasoning also explains why using coarser chords underestimates a smooth bent arc.

For a parametric curve, partition the parameter interval and write \(\Delta x_i=x(t_i)-x(t_{i-1})\), \(\Delta y_i=y(t_i)-y(t_{i-1})\). The mean value theorem applied to both coordinates gives intermediate points \(\xi_i,\eta_i\) such that

$$
\Delta s_i=|\Delta t_i|\sqrt{[x'(\xi_i)]^2+[y'(\eta_i)]^2}.
$$

Continuity of the derivatives makes the local speed well behaved as the mesh shrinks. The polygonal sums converge to the Riemann integral of \(\sqrt{[x'(t)]^2+[y'(t)]^2}\). If the parameter is increasing, \(|\Delta t_i|=\Delta t_i\), yielding the standard formula. If it decreases, orientation must be normalized or the absolute differential retained.

For polar coordinates, consider successive points \((r,\theta)\) and \((r+\Delta r,\theta+\Delta\theta)\). The squared Euclidean chord length can be expressed exactly as

$$
(\Delta r)^2+2r(r+\Delta r)(1-\cos\Delta\theta).
$$

As \(\Delta\theta\to0\), the relation \(2(1-\cos\Delta\theta)/(\Delta\theta)^2\to1\) and the product \(r(r+\Delta r)\to r^2\) show that the local squared displacement is asymptotic to \((\Delta r)^2+r^2(\Delta\theta)^2\). With \(\Delta r/\Delta\theta\to r'(\theta)\), division by \(\Delta\theta^2\) gives the local speed squared \(r^2+[r']^2\). Summing the local lengths and taking the limit proves the polar integral.

The polar derivation also clarifies the geometry of the radial and transverse components. For a small angular displacement, the tangent to the circle centred at the pole is perpendicular to its radius. The radial displacement follows the radius, while the angular displacement is tangent to the circle at the current radius. Their cross-effect is of smaller order than the leading squared terms, which is why the Pythagorean expression emerges in the limit.

To establish reparameterization invariance formally, let \(t=\phi(u)\) be differentiable and monotone, with nonzero derivative except possibly at isolated points. Then

$$
\sqrt{\left(\frac{dx}{du}\right)^2+\left(\frac{dy}{du}\right)^2}
=\sqrt{[x'(t)]^2+[y'(t)]^2}\,|\phi'(u)|.
$$

The substitution rule transforms the new speed integral into the old one over the corresponding parameter interval. If \(\phi\) is decreasing, the transformed bounds reverse; the orientation change cancels with the sign of \(dt\), leaving the same nonnegative length. This proof assumes the transformation does not retrace the curve. If it does, the integral correctly counts every pass.

A reliable solution method follows from the derivations. First specify the path and its endpoints, including which branch is meant. Second choose a coordinate form: Cartesian for a single-valued graph, parametric for simultaneous coordinates or vertical tangents, and polar when radius is a function of angle. Third compute derivatives with respect to the actual integration variable. Fourth construct the speed and translate endpoint conditions into limits. Fifth split at singular points or symmetry boundaries, evaluate each piece, and add. Finally check signs, repeated traversals, dimensions, and a geometric lower bound.

The partition proof can be made more explicit about why chord sums lead to an integral. For a fine partition, the mean value theorem writes each coordinate increment as a derivative at some intermediate parameter value multiplied by the parameter step. The chord norm is then the parameter step times the norm of the derivative vector, up to a quantity that tends uniformly to zero as the mesh shrinks because the derivatives are continuous on a compact interval. Summing these terms produces Riemann sums for the speed. This argument also shows why the regularity assumptions are convenient: they control how much the tangent can vary inside each small interval.

The graph proof is the special case of the same vector argument. The tangent vector of the graph is \((1,f'(x))\), whose norm is \(\sqrt{1+[f'(x)]^2}\). The parameterized tangent is \((x'(t),y'(t))\), whose norm gives the parametric speed. This unified view prevents a common conceptual mistake: the derivative is not itself the local length, but one component or ratio of the tangent direction. The norm of the full tangent vector is the local stretching factor from parameter change to spatial movement.

The exact polar chord calculation provides a second proof check. In polar coordinates, the squared distance between radii \(r\) and \(r+\Delta r\) separated by angle \(\Delta\theta\) is \((\Delta r)^2+2r(r+\Delta r)(1-\cos\Delta\theta)\). Dividing by \((\Delta\theta)^2\) and using the small-angle limit yields \((r')^2+r^2\). The identity retains the radial dependence of the transverse component; using only \(r\Delta\theta\) would omit radial movement, while using only \(\Delta r\) would omit turning.

The local polar argument assumes the two points lie on the same small portion of the trace. If a parameter interval jumps by a full turn or passes through a discontinuity, the small-angle limit cannot be applied across that jump as though it were a single smooth step. Split the interval where needed. Continuous differentiability of \(r(\theta)\) on each piece is a sufficient practical condition for applying the formula piecewise.

The graph and parametric formulas can be connected without assuming that \(x\) increases. If \(x'(t)>0\), then \(dy/dx=y'/x'\), and the graph integrand multiplied by \(dx=x'\,dt\) becomes \(\sqrt{(x')^2+(y')^2}\,dt\). If \(x'(t)<0\), the differential \(dx\) is negative along increasing \(t\), while a graph-length integral uses increasing \(x\). Reversing the graph limits contributes the matching sign; in an orientation-independent expression the factor is \(|x'|\,dt\). This is why a conversion that drops absolute values can fail for a curve whose horizontal coordinate decreases.

The same reasoning explains why slope alone is not enough for a parametric curve. The ratio \(dy/dx\) describes tangent direction when \(x'\neq0\), but not the rate at which the parameter traverses the curve. Multiplying the graph speed by the horizontal rate restores the true parametric speed. If \(x'=0\), the slope ratio is undefined even though the parametric speed \(|y'|\) may be finite. Parametric form is therefore more robust around vertical tangents.

For symmetry reductions, an integral identity can support the geometric argument. If a function \(g(t)\) is symmetric about the midpoint of an interval, then integrating over both sides gives twice the integral over one half. In arc-length applications, however, it is the speed or the geometric isometry that must be symmetric, not necessarily the original coordinate function. A parameterization can assign different rates on symmetric halves, so checking \(v(t)\) or using reflection of the geometric arcs is safer than relying on a sketch.

For implicit curves, differentiate the equation before substituting a branch. If the derivative contains \(y\) in the denominator, use the original equation to simplify its square and determine the sign of any expression extracted from a square root. At an endpoint where the derivative is undefined, evaluate the integral as a limit. The graphical appearance of a vertical tangent does not by itself imply infinite arc length.

## 4. Representative Worked Examples and Solutions

**Parabola cut by its latus rectum.** For \(y^2=4ax\), \(a>0\), use \(x=at^2,\ y=2at\). The latus rectum is \(x=a\), so its intersections correspond to \(t=\pm1\), and the vertex corresponds to \(t=0\). The upper and lower portions are reflections, so the total length is twice the integral from zero to one. The speed is \(2a\sqrt{1+t^2}\), hence

$$
S=2\int_0^1 2a\sqrt{1+t^2}\,dt
=2a\left[\sqrt{2}+\ln(1+\sqrt{2})\right].
$$

This value is linear in \(a\), as scaling requires. The endpoint conversion is essential: the line \(x=a\) gives a parameter endpoint, not a direct integration bound in \(t\) until the equation is solved.

**Loop of an implicit curve.** Let \(6y^2=x(x-2)^2\). The loop spans \(0\leq x\leq2\), with two symmetric branches. Implicit differentiation gives \(12y\,dy/dx=(x-2)(3x-2)\). Squaring and using the curve equation yields

$$
1+\left(\frac{dy}{dx}\right)^2=\frac{(3x+2)^2}{24x}.
$$

For \(0<x\leq2\), the positive square root is \((3x+2)/\sqrt{24x}\). One branch has length

$$
\int_0^2\frac{3x+2}{\sqrt{24x}}\,dx=\frac{4}{\sqrt3}.
$$

The integral is improper at zero but converges because its strongest singularity is proportional to \(x^{-1/2}\). Reflection across the horizontal axis gives a loop length \(8/\sqrt3\). A common failure is to omit the factor two or to use the whole loop formula on only one branch.

**Circle circumference by Cartesian form.** For \(x^2+y^2=a^2\), the upper semicircle is composed of two equal quadrants. On the first-quadrant graph, \(y=\sqrt{a^2-x^2}\) and \(dy/dx=-x/y\). Thus the graph speed is \(a/\sqrt{a^2-x^2}\). One quadrant has length

$$
\int_0^a\frac{a}{\sqrt{a^2-x^2}}\,dx=\frac{\pi a}{2}.
$$

The endpoint singularity is integrable. Multiplying by four gives \(2\pi a\). Alternatively, the parametric description \(x=a\cos\theta,\ y=a\sin\theta\) has constant speed \(a\) over \(0\leq\theta\leq2\pi\), giving the same result without an improper graph integral.

**Fractional-power graph.** For \(y=2x^{3/2}\) on \(0\leq x\leq1/3\), differentiation gives \(y'=3\sqrt{x}\). Hence

$$
S=\int_0^{1/3}\sqrt{1+9x}\,dx
=\frac{2}{27}\left[(1+9x)^{3/2}\right]_0^{1/3}
=\frac{14}{27}.
$$

This calculation illustrates a direct graph setup. The lower endpoint contributes \(1\) inside the bracket and the upper endpoint contributes \(8\); evaluating both before simplification prevents a lost constant. The answer exceeds the horizontal projection \(1/3\), consistent with the curve rising as \(x\) increases.

**Parametric circular arc.** For \(x=3\cos\theta,\ y=3\sin\theta\), \(0\leq\theta\leq\pi/4\), the speed is

$$
\sqrt{(-3\sin\theta)^2+(3\cos\theta)^2}=3.
$$

Therefore \(S=\int_0^{\pi/4}3\,d\theta=3\pi/4\). Since the angle is one eighth of a full turn, the result is also one eighth of the circumference \(6\pi\). This verifies both the limits and the constant-speed interpretation.

**Cycloid arch.** For \(x=a(\theta-\sin\theta)\), \(y=a(1-\cos\theta)\), \(0\leq\theta\leq2\pi\), the coordinate derivatives are \(a(1-\cos\theta)\) and \(a\sin\theta\). The speed simplifies to \(2a\sin(\theta/2)\), which is nonnegative on this interval. Thus

$$
S=\int_0^{2\pi}2a\sin(\theta/2)\,d\theta=8a.
$$

The sign observation is needed when taking the square root of \(\sin^2(\theta/2)\). On a larger interval, the absolute value must be retained or the integral split at sign changes.

**Equiangular spiral.** For \(r=ae^{k\theta}\), \(a>0\), \(k\neq0\), on \(0\leq\theta\leq2\pi\), one has \(r'=kr\). The polar speed is \(ae^{k\theta}\sqrt{1+k^2}\), giving

$$
S=\frac{a\sqrt{1+k^2}}{k}\left(e^{2\pi k}-1\right).
$$

The result is positive for either sign of \(k\). At \(k=0\), evaluate separately as a circle with length \(2\pi a\), rather than substituting into the expression with denominator \(k\).

**Archimedean spiral segment.** For \(r=a\theta\), \(a>0\), and \(0\leq\theta\leq\pi\), one has \(r'=a\), so

$$
S=a\int_0^\pi\sqrt{1+\theta^2}\,d\theta
=\frac{a}{2}\left[\pi\sqrt{1+\pi^2}+\ln\left(\pi+\sqrt{1+\pi^2}\right)\right].
$$

The radius begins at zero and grows linearly with angle. This calculation makes clear that the radius cannot simply be treated as constant and multiplied by the angle. Both the radial and transverse contributions are present, and the derivative is measured with respect to angle.

**Astroid circumference.** Let \(x=a\cos^3t,\ y=a\sin^3t\), with \(a>0\). The velocity components are \(-3a\cos^2t\sin t\) and \(3a\sin^2t\cos t\). Their squared sum simplifies to \(9a^2\sin^2t\cos^2t\), so the speed is \(3a|\sin t\cos t|\). On the first quadrant the absolute value can be removed. Its length is \(3a\int_0^{\pi/2}\sin t\cos t\,dt=3a/2\). Four reflected quadrants give circumference \(6a\). Integrating a full parameter interval without absolute values would cause positive and negative contributions to cancel incorrectly.

**Cardioid circumference.** For \(r=a(1+\cos\theta)\) over a full turn, \(r'=-a\sin\theta\). The polar integrand becomes \(a\sqrt{2+2\cos\theta}=2a|\cos(\theta/2)|\). Since the cosine changes sign at \(\theta=\pi\), split the integral there or retain the absolute value:

$$
S=2a\int_0^{2\pi}|\cos(\theta/2)|\,d\theta=8a.
$$

The cusp at the pole occurs at the angle where the radius becomes zero. The speed remains integrable, and the cusp does not make the circumference infinite.

## 5. Mathematical Extensions, Limits, and Common Errors

The integral of speed extends naturally to piecewise smooth curves. Split the parameter interval wherever the derivative is discontinuous, the curve changes branch, or a convenient symmetry point occurs. Compute the nonnegative length on each subinterval and add. If the curve has a corner, there is no unique tangent at the corner, but a finite corner does not create an extra length beyond the two incident pieces. If the curve has a cusp, inspect the speed near that point and test convergence.

Improper endpoints are handled by limits. Suppose a graph speed behaves like \(Cx^{-p}\) near zero, for \(C>0\). The local length is finite when \(p<1\) and diverges when \(p\geq1\). This comparison is a useful test after simplifying the integrand. It is not enough to observe that the derivative is unbounded; the integrated speed determines rectifiability. Similarly, a polar curve may approach the pole while its angular derivative grows, so both terms under the square root must be examined.

Symmetry should be established geometrically or algebraically. If a curve is reflected across an axis and the reflection maps the chosen first-half arc onto the second-half arc, the lengths agree. If an equation is even in a variable, that may indicate symmetry, but the parameter intervals and branches still need to correspond. State the half-arc being integrated and the transformation that produces the remainder. Multipliers such as two or four should be visible in the solution rather than introduced without explanation.

Several errors are especially consequential. Confusing \(dy/dt\) with \(dy/dx\) changes the speed. Using only one coordinate derivative in parametric form omits motion in the other coordinate. Omitting \(r^2\) in polar form ignores angular travel, while omitting \((dr/d\theta)^2\) ignores radial travel. Reversing bounds produces a negative definite integral, which cannot be length. In each case, return to \(ds^2=dx^2+dy^2\) or \(ds^2=dr^2+r^2d\theta^2\) to reconstruct the correct local displacement.

A square root creates sign obligations. In simplifying \(\sqrt{g(x)^2}\), write \(|g(x)|\) first. Remove absolute values only after proving the sign on the interval. This matters for trigonometric parameterizations over multiple quadrants and for algebraic numerators that change sign. The speed must remain nonnegative pointwise; an expression that becomes negative on part of the stated interval signals an incorrect simplification.

Limits must describe the requested endpoints in the selected variable. A line such as \(x=a\) does not mean the parameter equals \(a\); solve the parameterization for the corresponding parameter values. For a polar arc, convert each endpoint to an angle and choose an angular interval that follows the intended direction and number of turns. For a graph, use the horizontal coordinates only if the chosen branch is single-valued over the entire interval.

Repeated tracing is another subtlety. The speed integral measures distance travelled by the parameterized point, not just the set of locations occupied. If a parameter interval traces a closed curve twice, the integral counts two circuits. If the goal is the geometric circumference once, reduce the interval to one traversal. If the problem explicitly asks for total travel over a repeated motion, do not remove the repetitions.

When selecting among coordinate forms, compare the consequences rather than choosing by habit. A Cartesian formula can introduce an unbounded derivative near a vertical tangent; parametric speed may remain continuous there. A polar description may turn a symmetric radial curve into a simple function of angle, but the angle interval may cover a point more than once. A parameterization can remove branch ambiguity but can also conceal repeated tracing. A useful decision test is to write down the endpoint values in the candidate variable and verify that the variable changes monotonically through the desired arc, or else split the range at its reversals.

The derivative formulas can also be checked by units and limiting cases. For a circle of radius \(a\), the Cartesian speed is dimensionless relative to \(dx\), whereas a parametric speed with respect to angle carries length per angle. For a constant polar radius, setting \(r'=0\) must reproduce circular arc length. For a horizontal graph, setting \(f'=0\) must reproduce horizontal distance. A proposed general formula that fails these simple cases is incorrect before any difficult integration is attempted.

An algebraic result may have a correct integrand but a wrong primitive or endpoint substitution. Differentiate the claimed antiderivative to verify it, then substitute each endpoint independently. Expressions involving logarithms should have positive arguments on the interval, and roots should be interpreted as nonnegative. If a parameter appears in a denominator, isolate its zero case before simplifying. The equiangular spiral demonstrates this: the formula derived for nonzero \(k\) has a removable limiting value, but its direct substitution at zero is undefined.

Numerical evaluation requires the same care with the trace. A quadrature routine approximates the integral on the specified interval; it cannot detect that the wrong branch or an extra turn was selected. Preserve exact limits, split at singularities or sign changes, and use an error tolerance suited to the requested accuracy. When a result is numerical, compare it with endpoint-chord and projection bounds. A value below either bound points to an error in the formula, interval, or numerical procedure.

There is a useful relationship between speed and chord estimates. On a short interval, the mean value theorem approximates coordinate changes by their derivatives times the interval width. The straight chord is therefore approximately the tangent speed multiplied by that width. The curvature determines how rapidly the tangent direction changes and hence how close a coarse chord sum is to the true arc. Without a curvature bound, a chosen number of chords does not guarantee a specified error. A rigorous approximation either controls the variation of the derivative or uses a numerical integration method with an error estimate.

The graph formula can be restated using a local angle \(\phi\) that the tangent makes with the horizontal. Since \(\tan\phi=f'(x)\), the horizontal component of a small tangent length is \(dx=ds\cos\phi\). Therefore \(ds=dx/\cos\phi=\sqrt{1+\tan^2\phi}\,dx\), which is precisely the graph integrand. This interpretation shows why the correction factor is near one for small slopes and grows as the tangent approaches vertical. It is not a separate assumption; it is the geometric content of the same Pythagorean derivation.

Likewise, in the parametric form, the tangent vector \((x',y')\) gives the direction and rate of travel. If one component vanishes, the other still contributes. A point can move vertically while \(x'=0\), or horizontally while \(y'=0\). At a stationary parameter value both components vanish and the instantaneous speed is zero. Such a point can be a harmless pause or a cusp depending on how the curve approaches and leaves it, so local behavior rather than the single derivative value determines whether a split or limiting argument is helpful.

An interval may need to be split even when the curve is smooth, simply because one coordinate reverses direction. For a graph formula this can cause the graph assumption to fail globally; for a parametric formula it does not prevent integration, because the speed remains nonnegative. If a curve is traced forward and backward over the same segment, the parameterized length counts both passes. If the task is to find the geometric boundary length only once, choose an interval with no retracing. This distinction can be formalized by checking whether the parameterization is injective on the interval apart from identified endpoints.

The symmetry property is another consequence of the metric. A reflection changes coordinate signs but leaves squared displacements unchanged. For example, replacing \(y\) by \(-y\) preserves the Euclidean length element, so symmetric upper and lower branches of an equation \(y^2=g(x)\) have equal lengths over corresponding \(x\)-intervals. A rotation also preserves the metric and therefore equal angular sectors of a circle. These facts justify multipliers only after matching the endpoints under the transformation.

Piecewise continuous differentiability is often sufficient in applications. If a curve is continuously differentiable on finitely many adjoining parameter intervals and is continuous at the joins, its total length is the sum of the speed integrals on those intervals. The tangent may have a jump at a join, but the join itself has zero parameter width and contributes no separate segment. If the curve contains a gap or a jump discontinuity, however, the missing connecting distance is not included unless the requested path explicitly includes a segment joining the pieces.

For a polar curve passing through the pole, the representation can become non-unique at \(r=0\), because all angles correspond to the same point. The speed formula can still be applied on either side if \(r(\theta)\) is differentiable and the trace is continuous, but the interval should be split if the radial formula or derivative changes its behavior there. The cusp of a cardioid is a familiar finite-length case: the radial distance vanishes at one angle, yet the speed remains integrable. Non-uniqueness of coordinates at a point is not itself a length singularity.

The distinction between finiteness of an integral and smoothness is important. A curve can have a tangent that is undefined at finitely many points and still have finite length. Conversely, a continuous curve may oscillate so rapidly that its chord sums are unbounded, even though its endpoints and coordinate values remain bounded. The standard formulas are justified under regularity conditions that exclude such pathological behavior. In ordinary calculus problems, piecewise smoothness and convergence of any endpoint improper integrals provide the practical framework.

**Logarithmic secant graph.** For \(y=\ln(\sec x)\) on \(0\leq x\leq\pi/3\), differentiation gives \(dy/dx=\tan x\). Since \(1+\tan^2 x=\sec^2 x\) and \(\sec x\) is positive on this interval, the arc-length integrand is \(\sec x\). Thus

$$
S=\int_0^{\pi/3}\sec x\,dx
=\left[\ln|\sec x+\tan x|\right]_0^{\pi/3}
=\ln(2+\sqrt3).
$$

The interval is essential: a larger interval crossing a point where secant is undefined would require separate treatment. The absolute value in the antiderivative is standard, and positivity of its argument on the chosen interval makes the simplification valid.

An antiderivative is optional for defining length but not for justifying a numerical answer. When no elementary expression is available, state the exact integral and then, if requested, use a numerical method with a clear tolerance. Compare the numerical value against a chord lower bound and check its units. An unjustified straight-line approximation is not an arc-length calculation. A polygonal approximation can be used if the points lie in order along the curve and the error is controlled or the problem only requests an estimate.

When simplifying a radical, preserve the interval information until the sign has been determined. For example, \(\sqrt{(3x+2)^2/(24x)}\) equals \(|3x+2|/\sqrt{24x}\) for \(x>0\). On an interval where \(3x+2>0\), the absolute value can be removed; on an interval where it is negative, the numerator changes sign. In trigonometric examples, \(\sqrt{\sin^2 t}\) is \(|\sin t|\), which must be split at zeros or retained as an absolute value. Losing this step can turn positive speed into signed cancellation.

An implicit differentiation solution should state the branch before dividing by a coordinate. If the derivative formula divides by \(y\), it is valid only where \(y\neq0\). The squared derivative may simplify to an expression with a removable factor, but the original endpoints where \(y=0\) still require a limiting argument. Establish that the simplified integrand is nonnegative on the open interval and that its improper integral converges. This approach avoids treating an undefined derivative as though the curve itself ceased to exist.

The order of a complete solution matters for clarity. State the arc and its symmetry, write the chosen length formula, compute derivatives, substitute the curve equation if needed, simplify the speed with its sign conditions, set limits in the correct variable, and only then integrate. Keep a symmetry multiplier outside the integral so it remains visible. After evaluating, perform at least one independent check: compare with a chord, verify a known limiting case, differentiate the antiderivative, or test the scaling law. A correct-looking final number without a clear trace and bounds is difficult to audit mathematically.

Finally, check the result structurally. It must be nonnegative, scale linearly with any sole length parameter, and be no shorter than the endpoint chord. Verify that every branch and symmetry multiplier matches the described path. Substitute bounds into antiderivatives carefully and examine exceptional parameter values separately. These checks complement the calculus: the formulas measure a geometric trace, and the answer is correct only when both the integration and the trace agree with the requested arc.

The chord-sum definition gives a useful distinction between the length of a set and the length of a parameterized motion. If a continuous parameterization retraces an arc, the set of points is unchanged but the total variation of the motion increases. The speed integral records that repeated variation. A standard geometric circumference counts a once-traced boundary, so its parameter interval should cover the boundary exactly once. In proof or application, state which convention is being used whenever a parameterization is not one-to-one.

The convergence test near a singular endpoint can be made systematic. Suppose the speed is comparable to \(C(x-a)^{-p}\) as \(x\) approaches \(a\) from above, with \(C>0\). The improper integral is finite for \(p<1\) and infinite for \(p\geq1\). This comparison follows by integrating the power and is often enough; an exact antiderivative is unnecessary for deciding rectifiability. At a cusp or vertical tangent, finding the dominant power can settle whether the length is finite.

For a calculation with several pieces, keep each interval and its representation attached to the corresponding arc. One portion may be most naturally Cartesian while another is easier parametrically, but they can be added only if their endpoints meet and there are no gaps or overlaps. If two representations overlap on the same piece, adding both integrals double-counts it. A small route diagram or a sequence of endpoint labels is a rigorous organizational aid, not merely an illustration.

The limiting definition and the integral formula complement one another. The partition sums explain the geometric meaning and establish why the speed is integrated. The formula provides an efficient way to evaluate a smooth curve. The polygonal picture alone does not determine an exact value; the integral alone can be applied to the wrong route if limits are misidentified. A complete solution links both: it specifies the trace, identifies its local metric, and accumulates the speed over the correct interval.
