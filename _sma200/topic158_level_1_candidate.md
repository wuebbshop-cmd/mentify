## 1. Foundational Concepts, Definitions, and Axioms

Imagine a small workshop whose daily output is described by two changing quantities: how many work teams are active and how many finished items each team completes. The total output depends on both. If the number of teams rises while the pace per team stays fixed, output rises for one reason. If the pace rises while the number of teams stays fixed, output rises for another. When both change together, a useful account of the total change separates those two contributions. This picture is not a proof, but it gives a friendly way to think about a product whose factors vary: the product rule records how the combined quantity changes because either factor can change.

Now reverse the direction of the story. Differentiation tells how a product changes when its factors are known. Integration by parts starts with a product in an integral and uses that relationship in reverse. One factor is allowed to remain visible, while the other is replaced by an antiderivative. The product rule then tells us how to write the original integral as a product minus a simpler integral. The main idea is not to memorize a mysterious rearrangement. It is to recognize the product rule hiding inside an integral and undo part of it.

For differentiable functions $u$ and $v$, the product rule is

$$
\frac{d}{dx}(uv)=u\frac{dv}{dx}+v\frac{du}{dx}.
$$

Move the second term to the other side and integrate with respect to $x$. This gives

$$
\int u\frac{dv}{dx}\,dx=uv-\int v\frac{du}{dx}\,dx.
$$

Using the shorter differential notation, the same relationship is

$$
\int u\,dv=uv-\int v\,du+C.
$$

The constant $C$ is included because this is an indefinite integral. Every antiderivative in the resulting family differs from another by a constant on the interval being considered. In later examples it is convenient to write $+C$ once, at the end, rather than attach a separate constant to each intermediate antiderivative.

The letter $u$ names the factor that we intend to differentiate. The symbol $dv$ names the remaining factor together with the differential, so that integrating $dv$ gives $v$. Thus the choice has two consequences: differentiating $u$ must be manageable, and integrating $dv$ must also be manageable. The letter choices are conventional labels, not special functions. They can be renamed without changing the method, but once chosen they must be used consistently.

The formula is especially useful when the new integral, $\int v\,du$, is easier than the integral with which we began. That comparison is the practical test. If the remaining integral becomes longer, harder, or impossible to evaluate with the tools available, the choice has not helped. A product does not automatically call for integration by parts; it calls for it when the product-rule rearrangement creates a useful next step.

A quick first example shows the point. In $\int x e^x\,dx$, differentiating $x$ gives $1$, while integrating $e^x$ leaves $e^x$. Choosing $u=x$ and $dv=e^x\,dx$ changes the leftover integral into $\int e^x\,dx$, which is simpler because the factor $x$ has disappeared. The method is doing exactly what the workshop picture suggested: separate how the product changes into two contributions, then isolate the one we want.

The same method works for products that do not look like a polynomial times an exponential. In $\int x\cos x\,dx$, choosing $u=x$ removes the algebraic factor after differentiation, and the cosine has the simple antiderivative $\sin x$. In $\int \ln x\,dx$, the integrand seems to contain only one named function. It can still be viewed as a product, because $\ln x= (\ln x)\cdot 1$. The constant factor one has a very easy antiderivative, so integration by parts converts the logarithm into a product that can be handled.

The mnemonic LIATE can help make an initial choice. Its letters stand for logarithmic, inverse trigonometric, algebraic, trigonometric, and exponential. When a product contains two of these types, LIATE suggests that the type appearing earlier is often a sensible candidate for $u$. For example, it suggests choosing $x$ rather than $e^x$ in $x e^x$, and choosing $\ln x$ rather than a power of $x$ in $x^3\ln x$. It is a memory aid for a trial, not a theorem and not a guarantee. A good choice still has to make both operations possible and simplify the remaining integral.

Several ordinary decisions belong to the foundation of the method. Check whether a logarithm restricts the allowed values of $x$. Keep track of which factor is differentiated and which is integrated. Include the integration constant in an indefinite result. If an integral has limits, use the definite version and evaluate the boundary product at both ends. Finally, ask whether the answer can be differentiated back to the integrand. These checks turn a remembered formula into a dependable procedure.

## 2. Theorems, Lemmas, and Analytical Properties

The central result is an identity built from the product rule. It is sometimes called the integration-by-parts formula, but it is not an unrelated rule that must be accepted without reason. If $u$ and $v$ are differentiable, their product has derivative $u v' + v u'$. Rearranging gives $u v'=(uv)'-v u'$. Integrating both sides on an interval yields the relationship between the integral of $u v'$ and the integral of $v u'$. In differential notation, this is written $\int u\,dv=uv-\int v\,du$, with $+C$ for an indefinite integral.

A helpful way to identify the pieces is to begin with the actual integrand and write it as a product. In $\int x^3\ln x\,dx$, one convenient arrangement is $u=\ln x$ and $dv=x^3\,dx$. Then $du=dx/x$ and $v=x^4/4$. The new integral contains $x^3$ instead of the original product $x^3\ln x$ because multiplication by $v$ and by $du$ changes the algebra. The point is not that every logarithm must always be differentiated. The point is that this choice leaves a simple power integral after the formula is used.

The formula applies to products of functions whose relevant derivatives and antiderivatives exist on the interval under discussion. For the elementary exercises here, the required operations are familiar: differentiate powers and logarithms, integrate powers, exponentials, and sine or cosine, and use the inverse-tangent derivative when that exercise is chosen. If one of these operations is unavailable, the formula does not magically solve the problem. It only rewrites it. This is why choice matters more than simply spotting a product.

There are two common forms. The indefinite form is

$$
\int u\,dv=uv-\int v\,du+C.
$$

For a definite integral over $[a,b]$, the boundary terms are explicit:

$$
\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du,
$$

where $[uv]_a^b=u(b)v(b)-u(a)v(a)$. The definite formula is the same rearranged product rule integrated between two endpoints. It does not have a separate free constant, because the endpoint evaluation fixes a numerical value. If an antiderivative is computed first and then evaluated at the endpoints, the constant cancels, which is why the direct definite formula is often cleaner.

The relationship can also be checked by differentiating. Suppose a proposed answer for an indefinite integral is $uv-\int v\,du$. Differentiating the product gives $u v'+v u'$. Differentiating the subtracted antiderivative removes $v u'$, leaving $u v'$, the original integrand. This verification is powerful because integration by parts often produces a multi-line answer where a sign error is easy to make. The verification checks the final result rather than the memory of the steps.

The output of an integration-by-parts step may be a simpler integral, an integral of equal difficulty, or one that needs another application. Each outcome is informative. A simpler integral is the intended success. An equal-difficulty integral can appear in cyclic examples, where the original integral returns and can be solved algebraically. A chain of polynomial powers may become easier after each application because the degree drops. The method is therefore not limited to exactly one use.

The change in difficulty is visible in the polynomial-logarithm family. Differentiating $\ln x$ gives $1/x$, while integrating a nonnegative power $x^n$ gives $x^{n+1}/(n+1)$. Their product in the remaining integral has one fewer power of $x$ than before, and repeated use eventually reduces it to an ordinary power integral. For $\int x^3\ln x\,dx$, the first application gives a remaining integral proportional to $\int x^3\,dx$, which is already elementary. For $\int x^3(\ln x)^2\,dx$, one application lowers the logarithm power from two to one; another application then removes the logarithm. This is a legitimate repeated use of the same identity, not a new rule.

Logarithms require attention to their domains. The real function $\ln x$ is defined for $x>0$, so formulas involving $\ln x$ and its powers are interpreted on positive intervals. An exercise involving $\ln(x-1)$ has the real domain $x>1$. The antiderivative is stated on that domain, and differentiation should be checked there. A constant of integration may be different on separate disconnected intervals in a more general setting; in these elementary problems, one writes the constant for the interval on which the expression is defined.

The method preserves exact constants if the antiderivatives are computed correctly. For example, to integrate $e^{2x}$, the answer is $e^{2x}/2$, not merely $e^{2x}$. The factor $1/2$ later affects every term produced by integration by parts. Likewise, integrating $\cos(3x)$ introduces a factor $1/3$. These constants are not decorative. They are part of the antiderivative because differentiating $e^{2x}/2$ returns $e^{2x}$, and differentiating $\sin(3x)/3$ returns $\cos(3x)$.

LIATE is not included among the assumptions of the formula. It cannot prove that an integral is simpler, and it can suggest a poor choice for a particular integrand. The actual theorem says that any valid $u$ and $dv$ satisfy the identity. Practical problem solving asks which valid pair is useful. If both choices are possible, compare the remaining integrals, not the mnemonic alone. That distinction prevents a common misconception: LIATE is a selection heuristic; the product-rule formula is the mathematical identity.

Finally, repeated integration by parts needs a stopping rule. Continue while the new integral is simpler or while an algebraic cycle can be closed. Do not keep applying the formula to a form that repeats without a plan. In a cyclic example, label the original integral and the new companion integral, derive two equations, and solve them together. In a polynomial example, track the degree so that each differentiation moves toward zero. These observations explain when another application is useful and when it is simply creating work.

## 3. Formal Proofs, Derivations, and Methods

A complete derivation begins with the product rule rather than with the integral formula. Let $u=u(x)$ and $v=v(x)$ be differentiable. Then

$$
\frac{d}{dx}(u v)=u\frac{dv}{dx}+v\frac{du}{dx}.
$$

Subtract $v\,du/dx$ from both sides:

$$
u\frac{dv}{dx}=\frac{d}{dx}(uv)-v\frac{du}{dx}.
$$

Integrate both sides with respect to $x$. The integral of the derivative of $uv$ is $uv$ plus an arbitrary constant, giving

$$
\int u\frac{dv}{dx}\,dx=uv-\int v\frac{du}{dx}\,dx+C.
$$

Since $dv=(dv/dx)dx$ and $du=(du/dx)dx$, this becomes

$$
\int u\,dv=uv-\int v\,du+C.
$$

This derivation also identifies every sign: the integral involving $v\,du$ is subtracted because that term was moved across the equality before integration.

For a definite version, integrate the rearranged identity from $a$ to $b$:

$$
\int_a^b u v'\,dx=\int_a^b (uv)'\,dx-\int_a^b v u'\,dx.
$$

The fundamental theorem of calculus evaluates the first integral on the right as $u(b)v(b)-u(a)v(a)$. Therefore

$$
\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du.
$$

The boundary term is the value at the upper endpoint minus the value at the lower endpoint. It is not an extra integration constant. If either endpoint lies outside the domain or regularity interval of the factors, the formula must not be used across that endpoint without additional justification.

A useful procedural derivation for indefinite integrals is to set up a four-part record: the original integrand, the chosen $u$, the chosen $dv$, and the resulting $du$ and $v$. Then substitute into the identity before simplifying. This order reduces sign confusion. For instance, if $u=x$ and $dv=\cos x\,dx$, then $du=dx$ and $v=\sin x$. The product term is $x\sin x$; the remaining integral is $\int \sin x\,dx$, and it carries a minus sign from the formula. Since the antiderivative of sine is negative cosine, the two negatives create a plus cosine.

A good choice for $u$ generally has a derivative that is simpler than itself. A good choice for $dv$ has an antiderivative that is known and remains manageable when multiplied by $du$. This can be made into a concrete comparison. Before committing, mentally compute $du$ and $v$. Then inspect $v\,du$. If it is more complicated than the original integrand, reconsider the roles. The LIATE order can guide the trial when the two factors belong to different families, but it is not a proof of simplification. The resulting integral is the evidence.

For $\int x^3\ln x\,dx$, take $u=\ln x$ and $dv=x^3\,dx$. The differentials are $du=dx/x$ and $v=x^4/4$. Applying the formula yields

$$
\int x^3\ln x\,dx=\frac{x^4}{4}\ln x-\frac14\int x^3\,dx.
$$

The remaining power integral is $x^4/4$, so the result is

$$
\frac{x^4}{4}\ln x-\frac{x^4}{16}+C.
$$

To verify it, differentiate the first term using the product rule. This produces $x^3\ln x+x^3/4$. Differentiating the second term produces $-x^3/4$. The extra terms cancel, leaving $x^3\ln x$.

Repeated application is justified by applying the same identity to the remaining integral. For $\int x^2e^{2x}\,dx$, take $u=x^2$ and $dv=e^{2x}\,dx$. Then $du=2x\,dx$ and $v=e^{2x}/2$. The first step gives

$$
\int x^2e^{2x}\,dx=\frac{x^2e^{2x}}2-\int xe^{2x}\,dx.
$$

The new integral still contains a polynomial factor, but its degree is lower. Applying the formula again with $u=x$ and $dv=e^{2x}\,dx$ gives

$$
\int xe^{2x}\,dx=\frac{xe^{2x}}2-\frac{e^{2x}}4+C.
$$

Substituting this expression into the first step yields

$$
\int x^2e^{2x}\,dx=\frac{e^{2x}}4(2x^2-2x+1)+C.
$$

The two applications work because differentiating the polynomial lowers its degree from two to one and then to zero. The factors from integrating the exponential must be carried at both steps.

The same degree-reduction logic appears in $\int x^2\cos x\,dx$. First take $u=x^2$, $dv=\cos x\,dx$, so $du=2x\,dx$ and $v=\sin x$. Then

$$
\int x^2\cos x\,dx=x^2\sin x-2\int x\sin x\,dx.
$$

For the remaining integral, take $u=x$ and $dv=\sin x\,dx$, giving $v=-\cos x$. Thus

$$
\int x\sin x\,dx=-x\cos x+\sin x+C.
$$

Substitution gives

$$
\int x^2\cos x\,dx=x^2\sin x+2x\cos x-2\sin x+C.
$$

Differentiating confirms the answer: the terms involving $x^2\cos x$ survive, and the intermediate $2x\sin x$ and $-2x\sin x$ contributions cancel.

When the integral returns cyclically, keep the original integral as an unknown instead of trying to force a simpler one. Let $I=\int e^x\sin x\,dx$. One application with $u=\sin x$, $dv=e^x dx$ gives $I=e^x\sin x-J$, where $J=\int e^x\cos x\,dx$. A second application gives $J=e^x\cos x+I$. Substituting produces $I=e^x(\sin x-\cos x)-I$, so $2I=e^x(\sin x-\cos x)$ and

$$
I=\frac{e^x}{2}(\sin x-\cos x)+C.
$$

The equation is solved algebraically only after the integral has returned with the same coefficient. Keeping track of both minus signs is essential.

For a logarithm alone, introduce the factor one: $\int\ln x\,dx=\int (\ln x)\cdot1\,dx$. Set $u=\ln x$ and $dv=dx$. Then $du=dx/x$ and $v=x$, so

$$
\int\ln x\,dx=x\ln x-\int 1\,dx=x\ln x-x+C,
$$

for $x>0$. This proof demonstrates why a product with an implicit factor can still be treated by parts. It also shows why the domain should be stated: the real logarithm and its derivative here are defined for positive $x$.

The result extends immediately to $\int(\ln x)^2\,dx$. Put $u=(\ln x)^2$ and $dv=dx$. Then $du=2\ln x\,dx/x$ and $v=x$. One application gives

$$
\int(\ln x)^2\,dx=x(\ln x)^2-2\int\ln x\,dx.
$$

Using the formula just proved gives

$$
\int(\ln x)^2\,dx=x(\ln x)^2-2x\ln x+2x+C,
$$

again for $x>0$. Notice the method does not require the logarithm power to vanish immediately; it reduces the power from two to one, then the known logarithm integral completes the calculation.

A definite example shows how the boundary term and the remaining integral work together. For $\int_0^1 xe^x\,dx$, choose $u=x$ and $dv=e^x dx$. The formula gives $[xe^x]_0^1-\int_0^1e^x dx$. The boundary term is $e$, and the remaining definite integral is $e-1$, so the answer is $1$. The lower endpoint contributes zero because of the factor $x$. Writing both endpoint evaluations explicitly is safer than trying to remember them after simplification.

## 4. Representative Worked Examples and Solutions

### Example 1: A power beside an exponential

Evaluate $\int xe^x\,dx$. The two factors are $x$ and $e^x$. Differentiating the power removes it, while the exponential keeps the same form when integrated. Choose $u=x$ and $dv=e^x\,dx$. Then $du=dx$ and $v=e^x$. Substitution into the formula gives

$$
\int xe^x\,dx=xe^x-\int e^x\,dx=xe^x-e^x+C=e^x(x-1)+C.
$$

The important beginner decision is to differentiate $x$, not $e^x$. If we chose $u=e^x$ and $dv=x\,dx$, we could still apply the identity, but the remaining expression would involve $x^2e^x$ and would be more difficult. LIATE happens to favor the algebraic factor here, but the reason to accept the choice is the simpler remainder. Check by differentiation: the derivative of $xe^x-e^x$ is $e^x+xe^x-e^x=xe^x$. The two terms without $x$ cancel exactly.

### Example 2: A power beside cosine

Evaluate $\int x\cos x\,dx$. Let $u=x$ and $dv=\cos x\,dx$. Then $du=dx$ and $v=\sin x$. Therefore

$$
\int x\cos x\,dx=x\sin x-\int\sin x\,dx=x\sin x+\cos x+C.
$$

The sign comes from two places. Integration by parts first places a minus sign before the new integral. The antiderivative of $\sin x$ is $-\cos x$. Those two negatives make the final cosine term positive. A quick check is helpful: differentiating $x\sin x+\cos x$ gives $\sin x+x\cos x-\sin x$, leaving $x\cos x$. This cancellation is a useful way to spot a lost sign in the working.

### Example 3: The logarithm as a product with one

Find $\int\ln x\,dx$ for $x>0$. The integrand does not visibly display two nonconstant factors, so rewrite it as $\ln x\cdot1$. Choose $u=\ln x$ and $dv=dx$. Then $du=dx/x$ and $v=x$. The formula yields

$$
\int\ln x\,dx=x\ln x-\int x\frac{dx}{x}=x\ln x-x+C.
$$

The derivative of the answer is $\ln x+1-1=\ln x$. The domain matters because $\ln x$ is real-valued only when $x>0$. Avoid writing this answer as though it applied to all real $x$. Also, do not omit the negative $x$ term: it is the antiderivative of the remaining integral of one.

### Example 4: A polynomial times a logarithm

Evaluate $\int x^3\ln x\,dx$ for $x>0$. Choose $u=\ln x$ and $dv=x^3\,dx$. This gives $du=dx/x$ and $v=x^4/4$. Then

$$
\int x^3\ln x\,dx=\frac{x^4}{4}\ln x-\frac14\int x^3\,dx
=\frac{x^4}{4}\ln x-\frac{x^4}{16}+C.
$$

The logarithm is differentiated, even though its derivative introduces a denominator, because that denominator cancels one factor of the power after multiplying by $v$. The leftover integral is a plain power. To verify, differentiate the first term: the product rule produces $x^3\ln x+x^3/4$. The second term differentiates to $-x^3/4$, and only the required integrand remains. The cancellation confirms both the coefficient and the sign.

### Example 5: Repeating the method with an exponential

Find $\int x^2e^{2x}\,dx$. A single application will lower the power of $x$, but not remove it. First set $u=x^2$ and $dv=e^{2x}\,dx$. Then $du=2x\,dx$ and $v=e^{2x}/2$, so

$$
\int x^2e^{2x}\,dx=\frac{x^2e^{2x}}2-\int xe^{2x}\,dx.
$$

For the remaining integral, choose $u=x$ and $dv=e^{2x}\,dx$ again. This gives

$$
\int xe^{2x}\,dx=\frac{xe^{2x}}2-\frac{e^{2x}}4+C.
$$

Substituting and collecting terms yields

$$
\int x^2e^{2x}\,dx=\frac{e^{2x}}4(2x^2-2x+1)+C.
$$

The factor $1/2$ appears each time the exponential is integrated. Forgetting the second factor changes the answer. The first step is still useful because the polynomial degree drops from two to one; the second drops it to zero. Differentiate the factored result if you want to check it compactly: the derivative of the exponential contributes a factor two, while differentiating the quadratic polynomial supplies the remaining cancellation.

### Example 6: Repeated work with a trigonometric factor

Evaluate $\int x^2\cos x\,dx$. Choose $u=x^2$ and $dv=\cos x\,dx$, giving $du=2x\,dx$ and $v=\sin x$. The first step is

$$
\int x^2\cos x\,dx=x^2\sin x-2\int x\sin x\,dx.
$$

Apply the formula again to the remaining integral. Set $u=x$ and $dv=\sin x\,dx$, so $du=dx$ and $v=-\cos x$. Hence $\int x\sin x\,dx=-x\cos x+\sin x+C$. Substitute this result to obtain

$$
\int x^2\cos x\,dx=x^2\sin x+2x\cos x-2\sin x+C.
$$

It is easy to lose the negative sign in the antiderivative of sine. Keep the inner integral on its own line before substitution. When checking, differentiating $2x\cos x$ produces a $-2x\sin x$ term, while differentiating $-2\sin x$ gives $-2\cos x$; these terms cancel with the corresponding derivative contributions from the other terms, leaving $x^2\cos x$.

### Example 7: A cyclic exponential-trigonometric integral

Evaluate $I=\int e^x\sin x\,dx$. Choose the sine as $u$ and the exponential as $dv$. One application gives $I=e^x\sin x-J$, where $J=\int e^x\cos x\,dx$. Apply integration by parts to $J$ as well, taking $u=\cos x$ and $dv=e^x\,dx$. Since $du=-\sin x\,dx$, we obtain $J=e^x\cos x+I$. Substitute this into the first equation: $I=e^x\sin x-e^x\cos x-I$. Add $I$ to both sides and divide by two:

$$
I=\frac{e^x}{2}(\sin x-\cos x)+C.
$$

The repeated use is different from the power examples. The integral does not become simpler; it returns to the original one. Name it before beginning and solve the resulting algebraic equation. Do not continue another round without recognizing the cycle. Differentiating the final expression gives $e^x\sin x$, confirming the answer.

### Example 8: A squared logarithm

Find $\int(\ln x)^2\,dx$ for $x>0$. Treat the integrand as $(\ln x)^2\cdot1$. Put $u=(\ln x)^2$ and $dv=dx$. Then $du=2\ln x\,dx/x$ and $v=x$. The formula becomes

$$
\int(\ln x)^2\,dx=x(\ln x)^2-2\int\ln x\,dx.
$$

Using the logarithm result from Example 3 gives

$$
\int(\ln x)^2\,dx=x(\ln x)^2-2x\ln x+2x+C.
$$

The power of the logarithm has fallen from two to one. The second integral is already known, so a further parts step is unnecessary. A common error is to differentiate $(\ln x)^2$ as merely $1/x$; the chain rule also contributes the factor $2\ln x$. That factor two is responsible for the coefficient of the remaining logarithm integral.

### Example 9: An inverse-trigonometric factor

Use the source exercise $\int\tan^{-1}x\,dx$. View the integrand as $\tan^{-1}x\cdot1$. Choose $u=\tan^{-1}x$ and $dv=dx$, so $v=x$ and $du=dx/(1+x^2)$. Then

$$
\int\tan^{-1}x\,dx=x\tan^{-1}x-\int\frac{x}{1+x^2}\,dx.
$$

The remaining integral is evaluated by observing that the derivative of $1+x^2$ is $2x$. Thus it is $\tfrac12\ln(1+x^2)$, and

$$
\int\tan^{-1}x\,dx=x\tan^{-1}x-\frac12\ln(1+x^2)+C.
$$

This example illustrates why an inverse-trigonometric function can be a sensible $u$: its derivative is a rational expression that is easier to integrate in this case. It also shows that LIATE does not finish the problem by itself. The leftover integral still needs to be recognized and evaluated.

### Example 10: A definite integral and its boundary term

Evaluate $\int_0^1 xe^x\,dx$. Use $u=x$ and $dv=e^x\,dx$, so $v=e^x$ and $du=dx$. The definite formula gives

$$
\int_0^1 xe^x\,dx=[xe^x]_0^1-\int_0^1e^x\,dx.
$$

The boundary product is $1\cdot e^1-0\cdot e^0=e$. The remaining integral is $[e^x]_0^1=e-1$. Therefore the original definite integral equals $e-(e-1)=1$. This result is a number, so there is no $+C$. A reliable endpoint habit is to write the upper value and lower value explicitly before simplifying; that prevents a missing lower-end subtraction.


### Example 11: A power beside sine

Evaluate $\int x\sin x\,dx$. Let $u=x$ and $dv=\sin x\,dx$. The derivative of the power is one, and an antiderivative of sine is negative cosine, so $du=dx$ and $v=-\cos x$. The first product is therefore negative $x\cos x$. The remaining integral has the two negative signs from the formula and from $v$, which combine to a positive cosine integral:

$$
\int x\sin x\,dx=-x\cos x+\int\cos x\,dx=-x\cos x+\sin x+C.
$$

The result differs from the cosine example mainly in the sign of the antiderivative chosen for the trigonometric factor. This is a useful pair to compare because the same selection, differentiating $x$, produces a different sign pattern. When checking, the derivative of $-x\cos x$ gives $-\cos x+x\sin x$; the derivative of $+\sin x$ cancels the extra negative cosine, leaving the intended integrand.

### Example 12: A changed angle inside cosine

Find $\int x\cos(3x)\,dx$. Keep $u=x$ and integrate the trigonometric factor carefully. Since differentiating $\sin(3x)$ introduces a factor three, an antiderivative of $\cos(3x)$ is $\sin(3x)/3$. Thus $du=dx$ and $v=\sin(3x)/3$. Integration by parts gives

$$
\int x\cos(3x)\,dx=\frac{x\sin(3x)}3-\frac13\int\sin(3x)\,dx
=\frac{x\sin(3x)}3+\frac{\cos(3x)}9+C.
$$

There are two factors of three in the final cosine term: one from the first antiderivative and another from integrating sine of $3x$. Do not treat $3x$ as if it were simply $x$. A quick derivative check recovers the original product: the derivative of the first term contains $x\cos(3x)$ and an extra sine term, while the derivative of the second term cancels that extra sine term.

### Example 13: A single power times a logarithm

Evaluate $\int x\ln x\,dx$ for positive $x$. The logarithm is the factor that becomes simpler when differentiated. Choose $u=\ln x$ and $dv=x\,dx$, giving $du=dx/x$ and $v=x^2/2$. Then

$$
\int x\ln x\,dx=\frac{x^2}{2}\ln x-\frac12\int x\,dx
=\frac{x^2}{2}\ln x-\frac{x^2}{4}+C.
$$

This is the same idea as the cubic-log example, but the power is one rather than three. The new integral is simpler because the logarithm has disappeared. The factor one-half from integrating $x$ must remain in front of the remaining integral. Differentiating the result gives $x\ln x+x/2-x/2$, so the extra contributions cancel. The domain stays $x>0$ because the original logarithm requires positive input.

### Example 14: A shifted logarithm

Find $\int\ln(x-1)\,dx$ on its real domain $x>1$. Treat the integrand as $\ln(x-1)\cdot1$. A convenient choice is $u=\ln(x-1)$ and $dv=dx$, so $du=dx/(x-1)$ and we may take $v=x-1$, since its derivative is one. Then

$$
\int\ln(x-1)\,dx=(x-1)\ln(x-1)-\int 1\,dx
=(x-1)\ln(x-1)-(x-1)+C.
$$

Using $v=x-1$ rather than $v=x$ is a small adjustment that makes the cancellation transparent: multiplying $v$ by $du$ leaves exactly one. Both antiderivatives of one differ only by a constant, so the final family is unchanged. The shift in the logarithm also shifts the domain; writing $x>1$ is part of giving the answer correctly.

### Example 15: A constant inside the logarithm

Evaluate $\int\ln(2x)\,dx$ for $x>0$. With $u=\ln(2x)$ and $dv=dx$, we have $v=x$ and $du=dx/x$, because the derivative of $\ln(2x)$ is $1/x$. The formula gives

$$
\int\ln(2x)\,dx=x\ln(2x)-\int1\,dx=x\ln(2x)-x+C.
$$

A common hesitation is to split the logarithm into $\ln 2+\ln x$ and then integrate two terms. That is also possible, but it is unnecessary: the derivative of $\ln(2x)$ is already simple. The integration-by-parts form keeps the original logarithm visible and produces a single elementary remainder. To verify, differentiate $x\ln(2x)-x$; the derivative is $\ln(2x)+1-1$, as required.

### Example 16: A logarithm divided by a power

Consider $\int (\ln x)/x^2\,dx$ for $x>0$. Write the power as $x^{-2}$ and choose $u=\ln x$ and $dv=x^{-2}\,dx$. The antiderivative of $x^{-2}$ is $-1/x$, so $v=-1/x$, while $du=dx/x$. This gives

$$
\int\frac{\ln x}{x^2}\,dx=-\frac{\ln x}{x}+\int\frac{1}{x^2}\,dx
=-\frac{\ln x+1}{x}+C.
$$

The sign of $v$ is negative, but the formula subtracts the remaining integral, so the remaining term becomes positive before it is evaluated. The antiderivative of $x^{-2}$ is again negative, making the final contribution negative. Keeping those two sign decisions separate prevents a frequent error. Differentiating $-(\ln x+1)/x$ confirms that the result is $\ln x/x^2$.

### Example 17: A negative power times a logarithm

Evaluate $\int x^{-3}\ln x\,dx$ on $x>0$. Put $u=\ln x$ and $dv=x^{-3}\,dx$. Integrating the power gives $v=-1/(2x^2)$, and differentiating the logarithm gives $du=dx/x$. Substitution yields

$$
\int x^{-3}\ln x\,dx=-\frac{\ln x}{2x^2}+\frac12\int x^{-3}\,dx
=-\frac{\ln x}{2x^2}-\frac{1}{4x^2}+C.
$$

The final terms can be combined as $-(2\ln x+1)/(4x^2)+C$, but keeping them separate during the calculation makes the origin of each coefficient easier to see. Notice that the antiderivative of $x^{-3}$ is $-1/(2x^2)$, not a logarithm; logarithms occur when integrating the power $x^{-1}$. This distinction is especially important when negative powers appear beside logarithms.

### Example 18: A squared power beside sine

Find $\int x^2\sin x\,dx$. This is a natural repeated application. First choose $u=x^2$ and $dv=\sin x\,dx$, giving $du=2x\,dx$ and $v=-\cos x$. Thus

$$
\int x^2\sin x\,dx=-x^2\cos x+2\int x\cos x\,dx.
$$

The remaining integral is the cosine example already solved: $\int x\cos x\,dx=x\sin x+\cos x+C$. Substituting it gives

$$
\int x^2\sin x\,dx=-x^2\cos x+2x\sin x+2\cos x+C.
$$

The power drops from two to one, so another use is productive. The result uses the earlier integral as a building block rather than restarting the calculation. When checking, differentiate all three terms. The $-2x\cos x$ from the first term cancels the $+2x\cos x$ from the second, and the remaining extra sine terms cancel with the derivative of the last cosine term, leaving $x^2\sin x$.

### Example 19: A higher power beside a logarithm

Evaluate $\int x^2\ln x\,dx$ for $x>0$. Choose $u=\ln x$ and $dv=x^2\,dx$. Then $du=dx/x$ and $v=x^3/3$. The formula gives

$$
\int x^2\ln x\,dx=\frac{x^3}{3}\ln x-\frac13\int x^2\,dx
=\frac{x^3}{3}\ln x-\frac{x^3}{9}+C.
$$

This problem reinforces that one application is enough when differentiating the logarithm removes it and the resulting power is elementary. It is not necessary to repeat parts just because the original integrand includes a power. The coefficient $1/3$ appears once from integrating $x^2$, and the second $1/3$ comes from the outer factor multiplying the remaining integral. Keeping both produces the final denominator nine.

### Example 20: A definite trigonometric example

Evaluate $\int_0^{\pi/2}x\cos x\,dx$. The antiderivative from Example 2 is $x\sin x+\cos x$. Apply the limits:

$$
\int_0^{\pi/2}x\cos x\,dx=[x\sin x+\cos x]_0^{\pi/2}=\frac{\pi}{2}-1.
$$

At the upper endpoint, the product contributes $\pi/2$ and the cosine contributes zero. At the lower endpoint, the product is zero and the cosine is one, so the entire lower value must be subtracted. This illustrates why a definite integral may have a nonzero result even though one of the boundary product terms vanishes at one endpoint. There is no arbitrary constant in this evaluation.


A little more detail about the workshop analogy can help keep the two factors straight. In a product, neither factor is the whole story; each contributes to the change in the combined quantity. The product rule writes those contributions as two terms. Integration by parts takes the term associated with one factor and rearranges the relationship so that the other contribution is moved to the opposite side. The product term $uv$ records the combined factors, while the remaining integral records the contribution that must be subtracted. This is why the formula has a minus sign. The analogy helps with the direction of the method, but the product rule supplies the exact algebra.

The analogy should not be used to decide every technical detail. It does not tell us the antiderivative of a trigonometric expression or the domain of a logarithm. Those come from calculus rules. It simply gives a mental picture for why the formula involves both factors and why the product appears. Once the picture has served its purpose, use the actual derivatives and antiderivatives to complete the computation.

Consider again the shifted logarithm $\ln(x-1)$. Two valid antiderivatives of one are $x$ and $x-1$. Choosing $v=x-1$ makes the product with $du=dx/(x-1)$ simplify exactly to one. Choosing $v=x$ also works, but gives $x/(x-1)=1+1/(x-1)$ and requires one extra logarithmic integral. The final answers differ only by a constant and describe the same family on $x>1$. This shows that the choice of antiderivative for $dv$ can be adjusted for convenience, provided its derivative is still the specified factor. Simpler algebra is the reason to prefer one option.

### Definite example: a positive-endpoint logarithm and power

Evaluate $\int_1^2x\ln xdx$. Choose $u=\ln x$ and $dv=x dx$. Then $du=dx/x$ and $v=x^2/2$, so

$$
\int_1^2x\ln xdx=\left[\frac{x^2}{2}\ln x-\frac{x^2}{4}\right]_1^2=2\ln2-\frac34.
$$

The lower endpoint is positive, so the real logarithm is defined throughout. At the lower limit, the logarithmic product vanishes, but the correction term is $-1/4$. Subtracting the complete lower value adds $1/4$ to the answer. This example combines the two most common beginner slips in a definite logarithmic integral: forgetting the lower endpoint and overlooking a nonzero term when the logarithm itself is zero. There is no $+C$ in the final value.


### A logarithmic cycle as a learner's check

The integrand $(\ln x)/x$ can be read as $\ln x$ multiplied by the derivative of $\ln x$. With $u=\ln x$ and $dv=dx/x$, both $du$ and $v$ involve the logarithm. If $I$ denotes the integral, parts gives $I=(\ln x)^2-I$, so $I=(\ln x)^2/2+C$ for $x>0$. This is a helpful gentle example of a cycle: the method has not become stuck, but has produced an equation for the unknown. The equation must be solved rather than copied again. Differentiate the result and the chain rule gives $(\ln x)/x$, confirming the factor one-half.

For the definite version between one and $e$, the same result evaluates to $1/2$, because the logarithm is zero at one and one at $e$. This connects the indefinite constant and the definite boundary idea without adding a new rule: evaluate the antiderivative at the endpoints and subtract. The interval stays inside the positive domain, and the final answer is a number rather than a family.

## 5. Mathematical Extensions, Limits, and Common Errors

The most common first error is to write the right formula but use the wrong factor as $u$ or $dv$. The cure is not to trust the mnemonic blindly. Write down what happens to both factors: compute $du$ and find $v$. Then form $v\,du$ and inspect the new integral. If it is simpler than the old one, the selection is promising. If it introduces a higher power or a less familiar expression, consider swapping the roles. LIATE is useful as a first guess because logarithms and inverse trigonometric functions often simplify when differentiated, and powers often disappear after differentiation. But it is only a heuristic; the actual remainder decides whether the choice helped.

A second error is omitting the minus sign in $uv-\int v\,du$. It is especially easy to do when the antiderivative of $dv$ is itself negative, as happens with $dv=\sin x\,dx$. Keep the outer subtraction visible until the remaining integral is evaluated. For $\int x\sin x\,dx$, the formula gives $-x\cos x-\int(-\cos x)\,dx$, which becomes $-x\cos x+\sin x+C$. Writing the two signs separately makes the final plus sign understandable.

A third error is losing a constant multiplier while integrating a composite exponential or trigonometric function. The antiderivative of $e^{2x}$ contains a factor $1/2$, and the antiderivative of $\cos(3x)$ contains a factor $1/3$. Verify these small facts by differentiating them before using them in the larger calculation. A forgotten factor affects the product term and every later repeated step.

A fourth error is stopping after the first application when the remainder is still not integrated. In $\int x^2e^{2x}\,dx$, the first step leaves $\int xe^{2x}\,dx$; that is an intermediate expression, not a completed answer. Apply the formula again, then substitute the result back. Conversely, do not keep applying it after the integral cycles back to itself. For cyclic cases, name the original integral, derive the companion equation, substitute, and solve for the named quantity.

A fifth error is treating an indefinite and a definite integral as if they have identical final notation. An indefinite antiderivative needs $+C$. A definite integral uses the boundary product and has no arbitrary constant. If you evaluate an antiderivative at the limits, any constant cancels, but it is clearer to use $[uv]_a^b$ directly. Check that the endpoints lie in the domain of every factor before applying the formula.

Logarithm domains should be stated with the answer. The formula for $\int\ln x\,dx$ is valid for $x>0$. The expression $\ln(x-1)$ requires $x>1$. The result from an inverse-tangent example is defined for every real $x$, but its logarithm is $\ln(1+x^2)$, whose argument remains positive. These domain checks are short and prevent an answer from claiming values where its original integrand is not defined.

Differentiation is the strongest final check for an indefinite answer. Apply the product rule to terms such as $x^2\sin x$, differentiate every coefficient and factor, and combine terms. The unwanted pieces should cancel, leaving exactly the original integrand. For a definite answer, an exact antiderivative check plus careful endpoint subtraction is usually sufficient. A decimal approximation is not a substitute for checking signs or constants.

Integration by parts does not promise that every product becomes elementary. Its identity is valid when the required operations are valid, but usefulness depends on the chosen factors and the remaining integral. For elementary course problems, look for a decreasing polynomial degree, a logarithm whose derivative simplifies, an inverse-trigonometric derivative that leaves an integrable expression, or a repeated pattern that can be solved algebraically. If none appears, the formula may not be the best method available. Do not apply it merely because multiplication is visible.


A useful habit is to compare possible choices before writing a long derivation. For $\int xe^x\,dx$, choosing $u=x$ makes $du=dx$ and leaves an exponential integral. Reversing the roles is still allowed by the identity: take $u=e^x$ and $dv=x\,dx$. Then $du=e^x dx$ and $v=x^2/2$, so the remainder contains $x^2e^x$. That integral is more involved than the one we started with because the polynomial power has increased. The alternate choice is not algebraically forbidden; it is simply unhelpful. This distinction matters. A failed trial does not prove the formula wrong; it shows that a different split is needed.

For $\int\ln x\,dx$, the factor one is easy to overlook because it is invisible. If we insist on treating $\ln x$ as the part to integrate, then we have not made progress: integrating it is the original problem. Instead, differentiate the logarithm and integrate one. The new integrand is one, which is much simpler. This small example makes the roles clear: the choice of $u$ is often the factor that is awkward to integrate but easy to differentiate, while $dv$ should be the part with a known antiderivative.

A choice can be judged in three patient questions. First, can I differentiate the proposed $u$ without making a more complicated expression? Second, can I integrate the proposed $dv$ accurately, including any inner constant such as the two in $e^{2x}$? Third, after multiplying $v$ and $du$, is the remaining integral something I know how to do, or at least something simpler than before? These are not three separate theorems; they are a practical reading of the formula. When one answer is no, pause before substituting.

There is also a helpful difference between an intermediate line and a final answer. After one application to $\int x^2\cos x\,dx$, the expression $x^2\sin x-2\int x\sin x\,dx$ is accurate, but it is not the finished antiderivative because an integral remains. A complete solution continues until no unevaluated integral remains, or until a named cyclic integral has been solved. If the task is a definite integral, an unevaluated definite remainder likewise means the calculation is unfinished unless an exact representation of that remainder is explicitly wanted.

When checking an answer, do not differentiate only the first term and assume the rest works. In a product expression, every factor contributes. For example, differentiating $x\ln x-x$ requires the product rule on $x\ln x$; differentiating only the logarithm would miss the extra $\ln x$ term. In a repeated trigonometric result, derivatives of the several terms create contributions that cancel in pairs. Write each derivative before combining them. This is slower for one line but saves time by exposing a sign or coefficient error immediately.

A definite example can also be checked by comparing the direct formula with an antiderivative calculation. For $\int_0^1 x\cos x\,dx$, the indefinite result is $x\sin x+\cos x$. Evaluating at one gives $\sin 1+\cos 1$, while evaluating at zero gives one, so the definite value is $\sin 1+\cos 1-1$. In the direct form, the boundary product is $[x\sin x]_0^1=\sin 1$ and the remaining integral is $\int_0^1\sin x\,dx=1-\cos1$; subtracting it gives the same value. The agreement demonstrates that the endpoint version and antiderivative version are the same calculation.

The constant $C$ represents a family rather than an optional decoration. If an answer omits it, the displayed expression is one antiderivative, but not the full family requested by an indefinite integral. If an answer includes it twice in different places, those constants combine into one arbitrary constant; no extra information is gained. Keep a single $+C$ at the final line. In a definite integral, do not add one, because upper-minus-lower evaluation already produces the exact value and any constant would cancel.

In a logarithmic problem, the algebraic result and its domain belong together. For $\ln(x-1)$, the allowed real inputs satisfy $x-1>0$, so $x>1$. The expression $(x-1)\ln(x-1)-(x-1)+C$ is differentiated on that interval. For $\ln x$, use $x>0$. These conditions are not separate from the calculus: differentiating the logarithm uses its domain. If an endpoint lies at or beyond a place where the integrand is undefined, the ordinary definite formula cannot be applied across it as though all terms were continuous there.

A final self-check can be made without redoing the whole problem. Look at the final expression and ask whether its derivative has the same factors as the starting integrand, whether coefficients from inner angles have survived, whether a logarithm's input stays in its domain, and whether the answer should contain a constant or endpoint value. These questions are concrete and tied to the calculation, unlike a vague instruction to be careful. They guide a learner to the exact places where mistakes usually enter.

Keep the core mental model simple: choose a factor to differentiate, choose the remaining differential to integrate, substitute into the product-rule identity, simplify the new integral, and verify. Use LIATE to suggest a first choice, not to replace that test. Use repeated applications only when the remainder clearly decreases or when a cycle can be named and solved. Include a constant for indefinite results, include endpoints for definite results, respect logarithm domains, and differentiate the final expression to confirm it. With these habits, the formula becomes a flexible way to reverse part of the product rule rather than a pattern to copy without understanding.




