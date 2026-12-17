## 1. Foundational Concepts, Definitions, and Axioms

In an examination, arc length is first a route-identification problem and only then an integration problem. Two endpoints do not determine the answer if a curve offers several paths between them. A closed curve has matching start and finish points but nonzero length; a loop may mean its entire boundary or only one branch; an interval of a parameter may trace a segment more than once. Before writing a formula, mark the requested endpoints, identify the continuous piece between them, and state whether any symmetry or repeated tracing is involved.

The governing principle is to integrate local speed. Use the horizontal graph description when the required arc is a single-valued graph \(y=f(x)\). Use parametric coordinates when the problem gives \(x(t)\) and \(y(t)\), when the curve has vertical tangents, or when branches are naturally traced together. Use polar coordinates when radius is supplied as a function of angle. All three are explicitly available for arc-length work here; choosing one is not an unsupported extension but a decision about which representation best preserves the specified arc.

The formulas to have ready are

$$
\begin{aligned}
\text{Cartesian:}\quad&S=\int_a^b\sqrt{1+\left(\frac{dy}{dx}\right)^2}\,dx,\\
\text{Parametric:}\quad&S=\int_{t_1}^{t_2}\sqrt{\left(\frac{dx}{dt}\right)^2+
\left(\frac{dy}{dt}\right)^2}\,dt,\\
\text{Polar:}\quad&S=\int_\alpha^\beta\sqrt{r^2+
\left(\frac{dr}{d\theta}\right)^2}\,d\theta.
\end{aligned}
$$

The square root is a speed and therefore nonnegative. The integration variable must match the derivative in the formula. A graph derivative \(dy/dx\), a parameter derivative \(dy/dt\), and an angular derivative \(dr/d\theta\) answer different questions; substituting one for another without a chain rule produces a wrong local speed.

The formula selection decision can be made efficiently. If the curve is given as \(y=f(x)\) over the whole requested interval and the derivative is manageable, use Cartesian form. If a vertical line meets the requested piece more than once, if the curve is closed or looped, or if both coordinates are already functions of one parameter, consider parametric form. If the equation is \(r=f(\theta)\), especially for a spiral or radial curve, use polar form. A difficult integral may still result, but an appropriate representation avoids branch loss and usually simplifies the setup.

Endpoint limits are part of the formula, not decoration. A line condition such as \(x=a\) must be converted into a parameter value if integrating in \(t\). A point on a circle must be converted into an angle if integrating in \(\theta\). If a question names a quadrant, loop, latus rectum, or angular sector, translate that geometric phrase into bounds before integrating. Do not select bounds from a sketch alone when the equation gives exact endpoint conditions.

Symmetry is a time-saving tool with a proof obligation. If reflection maps the computed arc onto an uncomputed arc, their lengths are equal. State which portions correspond, integrate one, and apply the multiplier once. Do not multiply by two merely because an equation contains a square, and do not multiply by four if the interval already traces four quadrants. A short endpoint map prevents both omissions and double-counting.

Length is unchanged by reversing the direction along one arc, but a definite integral with reversed bounds changes sign. Write the limits in increasing order for a nonnegative speed, or explicitly reverse them before evaluation. A parameterization that traverses a curve twice accumulates twice the length. The required geometric trace, rather than a memorized label such as “circumference,” decides which limits to use.

An exam prompt may state an interval in one coordinate while the most convenient formula uses another. Do not mix the given bounds with a different integration variable. First derive the parameter value or angle at each endpoint, then write the integral. For a curve with \(x=at^2\), for example, the condition \(x=a\) leads to \(t=\pm1\); the coordinate value and parameter value happen to match only for special constants. Explicit conversion earns clarity and makes a wrong limit easier to spot.

When both branches of a curve meet at an endpoint, determine whether the integral is improper. If implicit differentiation divides by \(y\), the derivative may be undefined where \(y=0\). Integrate over an open interval and take the endpoint limit. A finite improper value is acceptable; the branch endpoint itself does not need a separate length term. This is especially important for loop problems, where the endpoint is also an intercept and the slope may be vertical.

The graph, parametric, and polar choices can be compared on the same circle. Cartesian form is useful when the question asks for a particular quadrant or uses \(x\)-limits, but the derivative becomes unbounded at the top or bottom point. Parametric form gives constant speed and is efficient for a full circumference. Polar form with constant radius makes the arc proportional to its angle. All are mathematically equivalent, but the question's endpoints and the desired proof style determine which is most efficient.

A fast way to protect this decision is to translate every phrase in the question into a geometric object. “From \(x=p\) to \(x=q\)” gives graph bounds only if \(x\) is the independent variable. “From \(t=p\) to \(t=q\)” gives parametric bounds. “From \(\theta=p\) to \(\theta=q\)” gives polar bounds. “The loop” generally requires both branches of a closed lobe. “The arc in the first quadrant” restricts the route to the part where both coordinates have the required signs. “The circumference” means one complete tracing, not an arbitrary parameter interval that may cover multiple circuits.

Some problems state a curve in one form but invite another. For \(x^2+y^2=a^2\), the Cartesian equation is available, but a sine-cosine parameterization makes speed constant. The best exam choice is the one that minimizes risk: if derivatives in the provided form are already simple, stay with it; if the graph derivative has an endpoint singularity or an implicit branch causes unnecessary algebra, convert to a natural parameter. Do not change representations midway unless the conversion is shown clearly.

For polar data, remember that the same point may have several angle descriptions. The interval must trace the arc in the intended order. A full-turn limit such as \(0\) to \(2\pi\) is not interchangeable with \(-\pi\) to \(\pi\) when the radial function or desired branch has a distinguished direction. Both may be full turns, but they can trace different portions for a non-periodic or restricted radial function. Check the actual endpoints by substituting the angles.

## 2. Theorems, Lemmas, and Analytical Properties

For a differentiable graph on an interval, the Cartesian theorem gives

$$
S=\int_a^b\sqrt{1+(dy/dx)^2}\,dx.
$$

It follows from \(ds^2=dx^2+dy^2\) and \(dy=(dy/dx)dx\). The integrand is at least one, so the length cannot be shorter than the horizontal projection. It is also no shorter than the endpoint chord. These bounds are valuable checks: a computed value below either bound cannot be the length of the specified graph arc.

For simultaneous coordinate functions, the parametric theorem gives

$$
S=\int_{t_1}^{t_2}\sqrt{(dx/dt)^2+(dy/dt)^2}\,dt.
$$

The integrand is the magnitude of the velocity vector. A parameter need not represent time and need not advance at a uniform rate. Reparameterizing a single smooth traversal changes the derivative and differential in compensating ways, leaving the length unchanged. A non-injective parameterization that repeats a segment is different: its speed integral counts each pass.

For \(r=r(\theta)\), polar length is

$$
S=\int_\alpha^\beta\sqrt{r^2+(dr/d\theta)^2}\,d\theta.
$$

The two squared terms represent transverse turning and radial change. A constant radius reduces the result to circular arc length. A varying radius adds radial motion. The angular limits decide whether the curve is followed through a fraction of a turn, one full turn, or several turns, so an angle interval must be checked against the requested route.

All three formulas come from the same chord limit. A small displacement has perpendicular coordinate components; the Pythagorean theorem combines them into a chord. As the partition is refined, the secant rates approach derivatives and the sum approaches the integral of speed. This proof pattern explains why the formulas use squares and square roots, and it is a useful recovery strategy if a formula is forgotten.

For a smooth graph \(f\), the derivative is a local slope, not a local length. The tangent vector is \((1,f')\), whose norm is the correction factor multiplying \(dx\). For a parametric curve, the tangent vector is \((x',y')\), and its norm multiplies \(dt\). For a polar curve, the local metric is \(ds^2=dr^2+r^2d\theta^2\). The common structure is speed times parameter increment.

Piecewise smooth curves are handled by splitting the interval and adding lengths. A cusp, vertical tangent, or implicit-curve endpoint can make a derivative undefined at one point without making the total length infinite. Treat such a point as an improper endpoint and test convergence. A local factor proportional to \(x^{-1/2}\) near zero is integrable; a factor proportional to \(1/x\) is not. Never classify the length from an unbounded derivative alone.

Symmetry follows from distance preservation. Reflection across an axis preserves each chord length, so corresponding upper and lower branches have equal arc length. Rotation gives the same conclusion for corresponding circular sectors. Use this only when the transformation maps precisely the interval under calculation to the rest of the requested arc. A diagram suggests symmetry; the equation or geometry justifies it.

The formulas also provide consistency checks. A horizontal graph has length equal to its horizontal span. A circle of radius \(a\) has circumference \(2\pi a\), whether obtained from Cartesian quarters, constant parametric speed, or constant-radius polar form. Uniformly scaling all coordinates by \(a\) scales length by \(a\), not by \(a^2\). Each check detects a different kind of setup or algebra error.

An endpoint chord is a lower bound even when the path bends sharply or crosses itself. For any partition, the sum of successive chord lengths is at least the direct distance from the first point to the last. Taking the limiting arc length preserves the inequality. A graph also has length at least its horizontal span because its local speed is at least one. Use the strongest easy bound available; if a loop begins and ends at the same point, the chord bound is zero, so compare a half-loop with its own endpoints instead.

Different prompt styles call for different emphasis. A “derive the formula” question rewards the short-chord limit and the reason the derivative appears. A “find the length” question rewards the correct representation, limits, and evaluated integral. A “show that” problem expects the final expression to be simplified to the stated form. A “sketch and find” problem requires the sketch to identify the loop or quadrant before the integral is set up. Writing a long general proof in a direct calculation can waste time, while jumping straight to an integral in a derivation problem can omit the main reasoning.

An exam may award setup marks independently of integration marks. To make the setup auditable, write the formula with its limits, substitute the actual curve derivatives, and show at least one simplification line before integrating. If symmetry is used, state the portion represented by the integral. If the endpoint is improper, indicate a limiting interpretation. These brief statements prevent a correct final number from appearing unsupported and help a reader see whether any later error is algebraic or geometric.

When a curve is supplied in implicit form, do not immediately solve for \(y\) if doing so creates a complicated radical. Implicit differentiation may give a simpler \(dy/dx\), especially when the length integrand uses only its square. Conversely, if the curve has a vertical tangent or multiple branches, a parametric representation can avoid division by a vanishing \(y\) or \(dx/dt\). Pick the route that makes both the interval and the speed transparent.

Use the formula's structure to catch derivative errors before integration. In graph form the local factor must be at least one. In parametric form, its speed must be at least the absolute value of either coordinate rate. In polar form, it must be at least \(|r|\) and at least \(|dr/d\theta|\). If simplification violates one of these inequalities on the interval, recheck the algebra under the radical.

The words “loop length” and “circumference” should be interpreted from the geometry, not from an assumed formula. For a loop described by \(y^2=g(x)\), the upper graph integral usually measures one side of the loop. The lower side has the same length if the equation is symmetric in \(y\), and the complete perimeter is twice the single-branch result. For a circle, a parameter interval from zero to \(2\pi\) already covers the full perimeter; multiplying that integral by four would count four circuits.

The derivative simplification can provide its own check. If a squared slope simplifies to a rational expression, combine terms over a common denominator before taking a square root. Factor the numerator and denominator, then determine the sign on the interval. A missed cross term in this algebra often produces a speed whose endpoint behavior contradicts the sketch. Substituting a simple interior value into both the unsimplified and simplified expressions is a quick arithmetic test.

The endpoint chord bound is particularly useful in a timed setting. If the endpoints are \(P\) and \(Q\), every curve joining them has length at least \(|PQ|\). For a graph, the length is also at least the absolute horizontal change, and at least the absolute vertical change. A claimed arc shorter than any of these quantities is impossible. A result only slightly above the chord can be plausible for a nearly straight arc; a strongly oscillating curve may be much longer. These observations can identify a missing branch factor before detailed recalculation.

For an implicit curve with two branches, test the branch coverage explicitly. From \(y^2=g(x)\), one normally has an upper branch \(y=+\sqrt{g(x)}\) and a lower branch \(y=-\sqrt{g(x)}\) wherever \(g(x)\geq0\). The derivative formula from implicit differentiation can be squared to obtain a common speed expression, but the result initially describes one graph branch over the chosen \(x\)-interval. The full loop requires another equal branch only if reflection in the horizontal axis maps the first onto it. Write this scope beside the integral.

One can check an antiderivative quickly by differentiating its main term rather than trusting a memorized pattern. For \(\int\sqrt{1+cx}\,dx\), differentiation of a proposed power expression should recover the square root with the correct coefficient. For \(\int\sec x\,dx\), differentiate the logarithm and simplify. Then evaluate upper and lower bounds separately. This check is often faster and more reliable than redoing a long substitution after a sign or factor error.

### Additional exam notes

The three formula choices can be recorded as a compact decision map:

| Information supplied | Useful representation | Main setup risk |
|---|---|---|
| One graph \(y=f(x)\) over an interval | Cartesian | Forgetting the derivative is squared |
| Both coordinates as functions of a parameter | Parametric | Using only one coordinate rate |
| Radius as a function of angle | Polar | Omitting either radial or angular motion |

Use the table as a prompt rather than a substitute for reasoning. A polar-looking curve can sometimes be parameterized more simply, and a graph can sometimes be split into branches. The final choice must still match endpoints and trace multiplicity.

## 3. Formal Proofs, Derivations, and Methods

Use the following exam sequence and write enough of it to make the reasoning visible.

1. **Identify the trace.** Name the curve segment, endpoints, branch, and traversal count. If a loop has two branches, say whether the first integral is one branch or the complete loop.
2. **Choose coordinates.** Select graph, parametric, or polar form based on the representation and the branch behavior. State the corresponding length formula before substitution.
3. **Translate endpoint conditions.** Solve for \(x\)-, \(t\)-, or \(\theta\)-limits in the selected variable. Check that the interval follows the required path once.
4. **Differentiate carefully.** Differentiate every coordinate with respect to the integration variable. For an implicit curve, differentiate implicitly and then use the original relation to simplify.
5. **Construct and simplify speed.** Square each rate, add, take the nonnegative root, and justify any removal of absolute values over the interval.
6. **Use symmetry or split pieces.** Apply a justified multiplier or divide at singularities, sign changes, and branch boundaries.
7. **Integrate and check.** Evaluate the definite integral, include units or exact form, and compare with a chord or known limiting case.

The Cartesian derivation starts with successive graph points \((x_{i-1},f(x_{i-1}))\) and \((x_i,f(x_i))\). Their chord has length \(\sqrt{(\Delta x_i)^2+(\Delta y_i)^2}\), which factors as \(\Delta x_i\sqrt{1+(\Delta y_i/\Delta x_i)^2}\) for increasing \(x\). By the mean value theorem, the secant slope equals \(f'(\xi_i)\) for an intermediate point. Summing gives Riemann sums for \(\sqrt{1+[f'(x)]^2}\), and taking the mesh to zero gives the graph formula.

For the parametric derivation, a small parameter increment produces coordinate changes approximately \(x'(t)\Delta t\) and \(y'(t)\Delta t\). The chord is approximately \(|\Delta t|\sqrt{[x'(t)]^2+[y'(t)]^2}\). Summing those chord lengths and taking the limit yields the speed integral. The absolute parameter increment explains why speed remains nonnegative even if a coordinate decreases. Limits should be oriented consistently so that the final definite integral is a positive length.

For polar form, compare nearby points with radii \(r\) and \(r+\Delta r\), separated by \(\Delta\theta\). Their squared chord is

$$
(\Delta r)^2+2r(r+\Delta r)(1-\cos\Delta\theta).
$$

Divide by \((\Delta\theta)^2\), use \(2(1-\cos h)/h^2\to1\), and let \(\Delta r/\Delta\theta\to dr/d\theta\). The limiting speed squared is \(r^2+(dr/d\theta)^2\), giving the polar formula. This derivation is especially useful when checking that a proposed polar integrand has not omitted radial or angular motion.

For an implicit Cartesian curve, do not assume \(y\) is positive or negative without identifying the branch. Differentiate the equation, solve for \(dy/dx\), and simplify its square using the curve equation. When taking the square root, use \(\sqrt{g^2}=|g|\), then determine the sign of \(g\) on the interval. If division by \(y\) made the derivative undefined at an endpoint, evaluate the resulting length integral as a limit from within the branch.

To handle a symmetry reduction, identify the map explicitly. For a curve invariant under \(y\mapsto-y\), the upper and lower pieces between matching \(x\)-coordinates are reflections. Reflection preserves Euclidean distance, so they have equal length. The complete loop length is twice one branch integral. In a parameterized setting, one can instead show that the speed has matching values over corresponding parameter intervals, but geometric reflection is usually clearer.

If a square root simplifies to a trigonometric absolute value, determine sign intervals before integrating. For example, \(\sqrt{\sin^2 t}=|\sin t|\). If the limits lie in one quadrant, its sign may be fixed. If the limits cross a zero, split the integral or retain the absolute value and evaluate piecewise. Removing absolute values without an interval argument can cause cancellation and a negative “length.”

Endpoint conversion is another derivation step, not an afterthought. For a parabola parameterized by \(x=at^2\), a latus rectum at \(x=a\) gives \(t=\pm1\), not \(t=a\). For a circle parameterized by sine and cosine, the coordinates of the endpoint determine the angle. For a polar curve, select angles that trace the correct direction; identical polar points can recur after a complete turn.

If a question asks for an arc from a point described geometrically, derive the limit equations explicitly. For a line intersection, substitute the line into the curve or parameterization. For a quadrant boundary, set the relevant coordinate to zero and choose the correct sign of the parameter. For a latus rectum, identify its equation before finding the parameter endpoints. These short steps show that the limits are consequences of the geometry rather than guesses.

For an implicit equation, preserve the original relation during differentiation and simplification. Differentiate both sides with respect to \(x\), solve for \(dy/dx\), then square the result if the arc integrand needs only the squared derivative. Substitute for \(y^2\) only after the derivative has been isolated. Cancel common factors on the open interval where they are nonzero, but note if a cancelled factor vanishes at an endpoint. This order reduces algebra errors and keeps the domain visible.

For trigonometric parameterizations, simplify the speed before integrating. Use \(\sin^2t+\cos^2t=1\) to remove constant circular speed, and use absolute values when a factor such as \(\sin t\cos t\) remains under a square root. If the specified interval stays inside one quadrant, state the sign. If it crosses a zero, split at that zero. Never integrate a signed tangent component in place of its speed.

When symmetry is available, decide whether to use it before calculating the antiderivative. A symmetric loop may be easiest as twice one branch; a full circle may be easiest as four Cartesian quarters or one complete parametric turn. The symmetry multiplier is independent of the speed simplification and should be displayed distinctly. This makes it possible to review the geometry even if the integration is lengthy.

For a proof question, the chord argument can earn reasoning credit even if a later arithmetic slip occurs. State that the arc is approximated by a sum of short chords, apply the Pythagorean theorem to each chord, replace difference quotients by derivatives in the limit, and identify the resulting integral. For polar form, explain the radial and small-angle displacements. Keep each step tied to the variable being integrated.

## 4. Representative Worked Examples and Solutions

**Parabola and latus rectum.** For \(y^2=4ax\), \(a>0\), take \(x=at^2,\ y=2at\). The endpoints on \(x=a\) correspond to \(t=-1\) and \(t=1\); the vertex is \(t=0\). Symmetry gives twice the upper-branch length. Since \(dx/dt=2at\) and \(dy/dt=2a\), the speed is \(2a\sqrt{1+t^2}\). Therefore

$$
S=2\int_0^1 2a\sqrt{1+t^2}\,dt
=2a\left[\sqrt2+\ln(1+\sqrt2)\right].
$$

Check that the result scales linearly with \(a\). The most likely lost mark is using an \(x\)-bound as a \(t\)-bound or forgetting the second branch.

**Implicit loop.** For \(6y^2=x(x-2)^2\), the intercepts bounding the loop are \(0\) and \(2\). Implicit differentiation gives \(12y\,dy/dx=(x-2)(3x-2)\). Substitution of \(y^2=x(x-2)^2/6\) gives

$$
1+(dy/dx)^2=\frac{(3x+2)^2}{24x}.
$$

The upper-branch length is \(\int_0^2(3x+2)/\sqrt{24x}\,dx=4/\sqrt3\). The endpoint at zero is improper but convergent, and the lower branch is its reflection. Thus the closed loop has length \(8/\sqrt3\). Show the factor two and do not call a single branch the whole loop.

**Circle by parametric coordinates.** For \(x=a\cos\theta,\ y=a\sin\theta\), a full circle uses \(0\leq\theta\leq2\pi\). The derivatives are \(-a\sin\theta\) and \(a\cos\theta\), so the speed is the constant \(a\). Integration gives \(2\pi a\). If only the first-quadrant arc is required, use \(0\leq\theta\leq\pi/2\) and obtain \(\pi a/2\). This is usually shorter than the Cartesian quarter-circle integral, whose derivative is unbounded at one endpoint.

**Circle by Cartesian coordinates.** For the upper-right quadrant of \(x^2+y^2=a^2\), solve for \(y=\sqrt{a^2-x^2}\), use \(0\leq x\leq a\), and differentiate to get \(dy/dx=-x/y\). The graph speed simplifies to \(a/\sqrt{a^2-x^2}\). Thus the quarter length is

$$
\int_0^a\frac{a}{\sqrt{a^2-x^2}}\,dx=\frac{\pi a}{2}.
$$

Four equal quadrants give \(2\pi a\). The integrand has an improper endpoint at \(x=a\), but the integral converges. This method is valuable when a question explicitly requires the Cartesian form; otherwise the parametric calculation is shorter. Do not treat the infinite endpoint slope as proof of infinite length.

**Fractional-power graph.** For \(y=2x^{3/2}\) from \(x=0\) to \(x=1/3\), \(dy/dx=3\sqrt{x}\), hence

$$
S=\int_0^{1/3}\sqrt{1+9x}\,dx
=\frac{2}{27}(8-1)=\frac{14}{27}.
$$

The result is larger than the horizontal span \(1/3\), as required for a rising graph. In the last line, preserve both endpoint contributions before simplifying.

**Circular parametric arc.** For \(x=3\cos\theta,\ y=3\sin\theta\) between \(\theta=0\) and \(\theta=\pi/4\), the speed is \(3\). The length is \(3(\pi/4)=3\pi/4\). The interval is one eighth of a revolution, so the value must agree with one eighth of the circumference \(6\pi\). This independent check verifies the angular limits and prevents confusion between degrees and radians.

**Equiangular spiral.** For \(r=ae^{k\theta}\) between zero and \(2\pi\), \(dr/d\theta=kr\). Thus the speed is \(ae^{k\theta}\sqrt{1+k^2}\), and for \(k\neq0\),

$$
S=\frac{a\sqrt{1+k^2}}{k}(e^{2\pi k}-1).
$$

For \(k=0\), the curve becomes a circle and must be handled separately, giving \(2\pi a\). Do not substitute zero into a formula containing division by \(k\).

**Logarithmic secant graph.** For \(y=\ln(\sec x)\) from zero to \(\pi/3\), \(dy/dx=\tan x\). Since \(\sqrt{1+\tan^2x}=\sec x\) on this interval, the length is

$$
S=\int_0^{\pi/3}\sec x\,dx
=\ln|\sec x+\tan x|\Big|_0^{\pi/3}
=\ln(2+\sqrt3).
$$

State the interval because the simplification and antiderivative depend on remaining away from points where secant is undefined.

**Cycloid arch.** For \(x=a(\theta-\sin\theta)\), \(y=a(1-\cos\theta)\), \(0\leq\theta\leq2\pi\), the derivatives are \(a(1-\cos\theta)\) and \(a\sin\theta\). Their squared sum is \(2a^2(1-\cos\theta)=4a^2\sin^2(\theta/2)\). The sine is nonnegative over the given interval, so speed is \(2a\sin(\theta/2)\), and

$$
S=\int_0^{2\pi}2a\sin(\theta/2)\,d\theta=8a.
$$

If the limits extended past \(2\pi\), the sign of the sine factor would have to be reconsidered; speed cannot be negative.

**Astroid circumference.** Let \(x=a\cos^3t,\ y=a\sin^3t\). The speed is \(3a|\sin t\cos t|\). On \(0\leq t\leq\pi/2\), integrate without absolute values to obtain \(3a/2\). Reflection symmetry gives four identical quadrants, so the circumference is \(6a\). This is a useful test of parametric symmetry: the sign of a coordinate derivative changes between quadrants, but speed remains nonnegative.

**Cardioid circumference.** For \(r=a(1+\cos\theta)\), \(0\leq\theta\leq2\pi\), one has \(dr/d\theta=-a\sin\theta\), and the polar integrand becomes \(2a|\cos(\theta/2)|\). Split at \(\theta=\pi\), where the sign changes, and integrate both halves. The result is \(8a\). A cusp occurs where \(r=0\), but the speed is integrable; no extra length is inserted at that single point.

**Archimedean spiral segment.** For \(r=a\theta\), \(0\leq\theta\leq\pi\), the radial derivative is \(a\). Hence

$$
S=a\int_0^\pi\sqrt{1+\theta^2}\,d\theta
=\frac{a}{2}\left[\pi\sqrt{1+\pi^2}+
\ln\left(\pi+\sqrt{1+\pi^2}\right)\right].
$$

Do not replace \(r\) by a constant or multiply the endpoint radius by the angular change. The point both turns and moves outward throughout the interval.

**Equation-form comparison for one arc.** Suppose a problem gives a circle and asks for a quarter circumference. The Cartesian solution shows how to derive the slope and handle an improper endpoint; the parametric solution gives a constant speed; the polar solution uses fixed radius. Before calculating, identify which form the prompt expects. If it does not prescribe one, choose the shortest transparent derivation and record why the limits represent one quarter. If a method is requested, using another formula may produce the right number but fail to demonstrate the requested skill.

## 5. Mathematical Extensions, Limits, and Common Errors

The most frequent setup error is selecting the formula before identifying the arc. A correct formula on the wrong branch is still a wrong answer. Draw or describe the relevant endpoints, determine whether the arc is one graph, a parametric trace, or an angular segment, and check if the interval covers it once. In particular, an implicit equation with \(y^2\) generally has two branches; a loop's length includes both only when the whole loop is requested.

The most frequent algebra error is treating a derivative as though it were already a length. In Cartesian form, the derivative contributes its square inside the square root. In parametric form, both coordinate rates are required. In polar form, both the radius and its angular derivative are required. If uncertain, rederive the local element from \(ds^2=dx^2+dy^2\) or \(ds^2=dr^2+r^2d\theta^2\).

The most frequent limit error is confusing a geometric coordinate with the integration variable. Translate endpoint conditions by substituting them into the parameterization or polar equation. Then test the bounds: do they give the stated endpoints, and does the interval trace the desired portion without extra revolutions? A line condition, quadrant description, or latus rectum must be converted rather than copied as an integral bound.

The most frequent symmetry error is applying a multiplier without checking coverage. State the one portion integrated and the transformation that maps it onto the remainder. For loops, a factor two normally accounts for upper and lower branches. For a circle, four equal quarters can recover the circumference. If the integral's own limits already cover all pieces, no additional multiplier belongs outside.

The most frequent sign error occurs after taking a square root. Use absolute values for \(\sqrt{g^2}\) and for trigonometric squares, then simplify only on an interval where the sign is known. Also distinguish nonnegative speed from oriented integration: speed is never negative, while a definite integral can be negative if its limits are reversed. Reverse the bounds or use increasing limits.

Singular derivatives require an improper-integral check. A derivative that is infinite at an endpoint can still yield finite length if the speed is integrable. Split at the endpoint, simplify the leading behavior, and test the limit. Conversely, a continuous curve is not automatically rectifiable if its oscillation is sufficiently severe, although standard differentiable textbook examples satisfy the needed regularity away from stated endpoints.

When a polar curve has a cusp at the pole, do not infer infinite length from the cusp. Compute the polar speed and test the integral. The cardioid \(r=a(1+\cos\theta)\) has a zero radius at one angle, but the resulting speed is integrable and its full length is finite. Conversely, a spiral that grows rapidly can have a large length even on a finite angular interval; both radial and transverse contributions matter.

Answer checks should be chosen to match the problem. Compare with the endpoint chord, verify the result is nonnegative, check linear scaling in a length parameter, and compare with a known circular arc when possible. For an exact antiderivative, differentiate it. For a numerical result, preserve the interval, report reasonable precision, and ensure the numerical value respects geometric lower bounds. A value smaller than the chord or horizontal projection is impossible.

A final review should distinguish four independent error types. A **trace error** selects the wrong branch, endpoint, or number of turns. A **calculus error** differentiates incorrectly or uses the wrong independent variable. A **sign error** removes an absolute value or reverses limits. An **evaluation error** loses a constant, endpoint contribution, or symmetry factor after the integrand is correct. Identify which category could explain an implausible result before repeating the entire solution.

Do not use the visual size of a drawing as a numerical scale. A schematic diagram may not be drawn proportionally. Use it to identify topology, branches, and likely symmetry, then use equations for exact endpoints and lengths. Similarly, a rough estimate can test plausibility but cannot replace the integral when an exact answer is requested.

If the exact integral has no elementary antiderivative, a correct setup still demonstrates the central theorem. Preserve the definite integral with exact bounds, and give a decimal approximation only if requested or permitted. State how the approximation was obtained and retain sufficient precision until the end. Never round an integrand or endpoint early if doing so could affect the final value.

An unusual answer can sometimes be correct. Arc length need not be a simple multiple of a radius, and a logarithm may naturally appear in a parabola or spiral calculation. Check the units, positivity, scale dependence, endpoint chord, and limiting cases rather than rejecting a result solely because it looks unfamiliar. If those checks pass and the integral derivation is sound, retain the exact form.

An approximation should be the last step, not a way to avoid setting up the mathematics. If the antiderivative is unavailable, the exact definite integral still records precisely what must be computed. If a decimal is required, use sufficient precision and state it to a sensible number of places. Do not round the parameter limits before integration, and do not compare a rounded result with an exact chord in a way that suggests a false contradiction.

For a full closed curve, decide whether the limits represent a complete traversal before doing any periodic simplification. A trigonometric parameter may have a shorter period in one coordinate than in the pair \((x(t),y(t))\), or the pair may repeat after a longer period. Check when both coordinates return to their starting values. Counting one coordinate's period alone can omit part of the curve or count it more than once.

For a polar curve, the angle interval may describe more than the set of geometric endpoints. A spiral does not return to its starting radius after a full turn, while a periodic radial curve may revisit the same point after a shorter interval. Use the actual function \(r(\theta)\) to determine the trace. If the problem explicitly gives angular limits, use them; if it names a complete boundary, determine the smallest interval that traces that boundary once.

If a result is unexpectedly small, check for a missing factor from symmetry or an omitted squared derivative. If it is unexpectedly large, check for duplicated turns, incorrect endpoint conversion, or a derivative taken with respect to the wrong variable. Then test the algebra by inserting a simple point into the unsimplified and simplified speed expressions. This targeted diagnosis is faster than restarting the entire solution and reinforces the geometric meaning of each term.

Time management should protect the setup marks. Write the right formula, correct variable and limits, and differentiated expressions before attempting a difficult antiderivative. If an integral remains unevaluated, retain the correct definite integral rather than replacing it with an unsupported estimate. Then use any remaining time to verify endpoint conversion, symmetry factors, signs, and units. Most preventable losses in arc-length work occur before integration, not in the final antiderivative.

Use the following final checklist before submitting:

- Does the formula match the supplied curve representation?
- Does each derivative use the same variable as the differential?
- Do the bounds map to the stated endpoints?
- Does the interval trace the specified branch and number of turns?
- Is each symmetry multiplier supported by a reflection or rotation?
- Is the simplified speed nonnegative throughout the interval?
- Have singular endpoints been treated as limits?
- Is the final value at least a relevant chord length and in the right scale?

The checklist is deliberately ordered. The first four items settle the trace and calculus setup. The next three handle geometry and signs. The final item tests the result after evaluation. If time is short, these checks catch more serious errors than redoing routine algebra without a specific concern.

When presenting a result, keep exact constants and radicals until the final line. A decimal approximation can be added after the exact value, but rounding intermediate values can alter the answer. Include a unit if the coordinates carry one. For a curve whose scale is \(a\), factor \(a\) outside the integral early; this makes dimensional consistency obvious and reduces algebra.

A symmetry factor must be applied to the desired path, not to an arbitrary formula. For instance, integrating over \(0\leq t\leq1\) for the upper half of a parabola and multiplying by two is valid because \(t\mapsto -t\) reflects the upper branch to the lower branch. Integrating over \(-1\leq t\leq1\) already includes both and requires no multiplier. Writing the interval in words before calculating prevents applying both approaches at once.

If the problem asks to “show” a known circumference, your proof should begin with the curve equation or parameterization and end with the length. Quoting the known formula alone does not establish it. If the task asks only to find a particular arc, a complete derivation of the general theorem is unnecessary; state the theorem, apply it accurately, and show the key simplification. Match the proof detail to the command word.

The same principle applies to approximations. A sketch can indicate which branch is intended but cannot determine an exact length. A chord sum can approximate the arc, but an exact answer requires the limiting integral or a justified closed-form evaluation. If no elementary antiderivative exists, the exact definite integral remains a mathematically meaningful answer; a decimal should be added only with a suitable method and precision.
