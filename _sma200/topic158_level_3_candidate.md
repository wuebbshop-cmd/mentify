## 1. Foundational Concepts, Definitions, and Axioms

Integration by parts is a method for reversing part of the product rule. In a timed problem, first decide whether the integrand is a product for which this reversal is likely to reduce work. Products involving a power and an exponential or trigonometric factor often qualify because differentiating the power lowers its degree. A logarithm or inverse-trigonometric function multiplied by another factor often qualifies because differentiating it can simplify it. A product alone is not enough: the chosen antiderivative of the remaining factor must be available, and the new integral must be manageable.

The governing identity is

$$
\int u\,dv=uv-\int v\,du+C.
$$

It follows from $d(uv)=u\,dv+v\,du$. For a definite integral,

$$
\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du,
$$

where the bracket is upper value minus lower value. The indefinite form produces a family and therefore ends with one constant. The definite form produces a number and has no arbitrary constant. Confusing these two forms creates avoidable omissions.

A useful first decision is to identify exactly what will be differentiated and exactly what will be integrated. The chosen $u$ should generally become simpler under differentiation. The chosen $dv$ should have a known antiderivative $v$. Before proceeding, form $v\,du$ mentally. If it is a simpler integral, continue. If it is more complicated, revise the choice. This quick comparison often saves more time than immediately writing a long derivation from an untested split.

LIATE can organize a first choice. Its categories are logarithmic, inverse trigonometric, algebraic, trigonometric, and exponential. When two different categories multiply, the earlier one often suggests $u$. This explains the usual choices $u=x$ for $xe^x$, $u=x$ for $x\cos x$, and $u=\ln x$ for $x^3\ln x$. But LIATE is not a theorem, not an official ranking of all integrals, and not a guarantee of success. In an exam solution, the mathematical justification is the simpler remainder, not the mnemonic by itself.

The factor one is often implicit. For $\int\ln x dx$, write $\ln x\cdot1$; for $\int\tan^{-1}x dx$, write $\tan^{-1}x\cdot1$. Then choose the logarithm or inverse tangent as $u$ and $dv=dx$. The derivative simplifies the named function, while the antiderivative of one is $x$. This pattern is high yield because learners may overlook integration by parts when the integrand appears to contain only one factor.

Repeated application is indicated when the remainder visibly decreases. A polynomial power should fall after differentiation, and each integration of an exponential or trigonometric factor must retain its scale coefficient. If the original integral returns after two applications, do not continue a loop: name it, derive the companion equation, substitute, and solve algebraically. Cyclic return is a distinct pattern from degree reduction.

Every answer should be checked against the exact task. An indefinite result must differentiate to the integrand and include $+C$. A definite result must use both endpoints, with the lower expression subtracted. Logarithmic inputs impose domain restrictions, and an endpoint outside that domain invalidates direct substitution. The final review should focus on the places where parts solutions are vulnerable: the choice, the outer minus sign, inner-function constants, repeated-step coefficients, endpoint evaluation, and domain.

## 2. Theorems, Lemmas, and Analytical Properties

The product-rule identity is the only theorem needed to justify the method. If $(uv)'=u'v+uv'$, then $uv'=(uv)'-u'v$. Integration gives the indefinite formula. On an interval $[a,b]$, integration and the fundamental theorem give the definite version with $[uv]_a^b$. LIATE does not enter this proof. A strong solution may mention the mnemonic to explain a choice, but it should show the selected $du$ and $v$ and write the new integral so the reduction can be checked.

A reliable selection record contains four items: $u$, $dv$, $du$, and $v$. Then write the product term $uv$ and the remaining integral $\int vdu$. This layout exposes whether the roles have been swapped or the sign omitted. In particular, if $v$ contains a negative sign, retain it inside the integral until the outer subtraction is applied. Simplifying both signs mentally too early is a common source of errors.

For a power-logarithm product, choose the logarithm as $u$ and the power differential as $dv$. For $n\ne-1$ and $x>0$,

$$
\int x^n\ln x\,dx=\frac{x^{n+1}}{n+1}\ln x-\frac{x^{n+1}}{(n+1)^2}+C.
$$

The formula follows because $v=x^{n+1}/(n+1)$ and $du=dx/x$, leaving $x^n/(n+1)$ to integrate. This covers examples such as $x\ln x$, $x^2\ln x$, and $x^3\ln x$. The case $n=-1$ is excluded because integrating $x^{-1}$ gives a logarithm and the displayed denominator would vanish; handle that case separately rather than substituting $n=-1$ into the formula.

For a nonnegative integer $n$ and nonzero $a$, define $E_n=\int x^n e^{ax}dx$. Parts gives

$$
E_n=\frac{x^ne^{ax}}a-\frac{n}{a}E_{n-1}.
$$

The degree drops by one. This relation explains why repeated application terminates for a polynomial times an exponential. Each step contains a factor $1/a$, so the antiderivative of $e^{ax}$ must be checked before using the recurrence. For a scaled trigonometric factor, analogous recurrences alternate sine and cosine while lowering the polynomial degree; they are simply repeated applications of the same identity, not a separate table method.

A cyclic problem is recognized when the second application recreates the original unknown. Let $I=\int e^x\sin xdx$ and $J=\int e^x\cos xdx$. The first application gives $I=e^x\sin x-J$; the second gives $J=e^x\cos x+I$. Substitution makes $I$ appear on both sides, so collect terms and solve. A missing factor of two is a typical error because the final coefficient appears only after both occurrences of $I$ are moved together.

The logarithm formula is an important special case:

$$
\int\ln xdx=x\ln x-x+C,\qquad x>0.
$$

The inverse-tangent formula is another useful case:

$$
\int\tan^{-1}x dx=x\tan^{-1}x-\tfrac12\ln(1+x^2)+C.
$$

Both come from pairing the named function with one. The second uses $(\tan^{-1}x)'=1/(1+x^2)$ and then recognizes $x/(1+x^2)$ as half the derivative of the denominator. The inverse-tangent result holds for all real $x$ because $1+x^2$ is positive.

Domains are part of correctness. The real expression $\ln x$ requires $x>0$; $\ln(x-1)$ requires $x>1$; and $\ln(2x)$ requires $x>0$. State the domain when giving an antiderivative. For a definite integral, the interval must lie within the domain and satisfy the ordinary hypotheses of the definite formula. A singular endpoint cannot be substituted casually.

Differentiation is the most efficient check for an indefinite answer. Apply the product and chain rules to the complete result and combine terms. The extra derivative terms introduced by the product term should cancel those from the subtracted integral. For a definite result, verify upper-minus-lower evaluation separately. The check is not a substitute for showing a valid method, but it is a powerful way to catch a sign, coefficient, or endpoint error.

## 3. Formal Proofs, Derivations, and Methods

### The product-rule derivation

Write the product rule and isolate the term whose integral is wanted:

$$
(uv)'=u'v+uv',\qquad uv'=(uv)'-u'v.
$$

Integrating gives

$$
\int uv'dx=uv-\int u'v dx+C.
$$

Since $dv=v'dx$ and $du=u'dx$, this is $\int u\,dv=uv-\int v\,du+C$. For definite limits, integrate the rearranged equation from $a$ to $b$ and evaluate the derivative term:

$$
\int_a^b uv'dx=[uv]_a^b-\int_a^b vu'dx.
$$

This derivation determines the minus sign and boundary orientation. It also supplies a check: differentiating the right-hand antiderivative must reconstruct $uv'$.

### Worked choice: $\int xe^x dx$

Take $u=x$ and $dv=e^x dx$. Then $du=dx$, $v=e^x$, and

$$
\int xe^x dx=xe^x-\int e^x dx=e^x(x-1)+C.
$$

The remaining integral has lost the algebraic factor. Reversing the choice would produce a higher power of $x$ in the remainder. To verify, differentiate: $(xe^x-e^x)'=e^x+xe^x-e^x=xe^x$. This is a complete exam solution because it states the roles, shows the application, evaluates the remainder, and checks the result.

### Worked choice: $\int x\cos x dx$

Take $u=x$, $dv=\cos xdx$. Then $du=dx$, $v=\sin x$, and

$$
\int x\cos xdx=x\sin x-\int\sin xdx=x\sin x+\cos x+C.
$$

The sign of the final cosine term is positive: the formula subtracts the integral of sine, and sine integrates to negative cosine. Differentiation gives $\sin x+x\cos x-\sin x=x\cos x$. If the sign were negative, the unwanted sine terms would add rather than cancel.

### Worked choice: $\int x^3\ln x dx$

For $x>0$, set $u=\ln x$, $dv=x^3dx$. Thus $du=dx/x$, $v=x^4/4$, and

$$
\int x^3\ln xdx=\frac{x^4}4\ln x-\frac14\int x^3dx
=\frac{x^4}4\ln x-\frac{x^4}{16}+C.
$$

The derivative of the first term produces an extra $x^3/4$, canceled by the derivative of the second. The logarithm is differentiated because that removes it; LIATE suggests this choice but does not prove it.

### Worked choice: $\int x^2e^{2x}dx$

Set $u=x^2$, $dv=e^{2x}dx$. Then $du=2x dx$, $v=e^{2x}/2$. The first step is

$$
I=\frac{x^2e^{2x}}2-\int xe^{2x}dx.
$$

Apply parts again to the remaining integral, using $u=x$ and $dv=e^{2x}dx$:

$$
\int xe^{2x}dx=\frac{xe^{2x}}2-\frac{e^{2x}}4+C.
$$

Therefore $I=e^{2x}(2x^2-2x+1)/4+C$. The degree decreases at each application. The two factors of one-half arise from the two integrations of $e^{2x}$; omitting either alters the final coefficients.

### Worked choice: $\int x^2\cos xdx$

The first application gives $x^2\sin x-2\int x\sin xdx$. In the remaining integral choose $u=x$, $dv=\sin xdx$, so $v=-\cos x$. This gives $\int x\sin xdx=-x\cos x+\sin x+C$. Substitution yields

$$
\int x^2\cos xdx=x^2\sin x+2x\cos x-2\sin x+C.
$$

Differentiation creates terms $2x\sin x$ and $-2x\sin x$, and terms $2\cos x$ and $-2\cos x$; they cancel, leaving $x^2\cos x$. Showing the intermediate integral makes the repeated method auditable.

### Worked choice: $\int (\ln x)^2dx$

For $x>0$, choose $u=(\ln x)^2$ and $dv=dx$. Then $du=2\ln xdx/x$, $v=x$, and

$$
\int(\ln x)^2dx=x(\ln x)^2-2\int\ln xdx
=x(\ln x)^2-2x\ln x+2x+C.
$$

The chain rule contributes $2\ln x$ when differentiating the square. A derivative check gives $(\ln x)^2+2\ln x-2\ln x-2+2=(\ln x)^2$. The terms cancel exactly.

### Worked choice: $\int\tan^{-1}x dx$

Set $u=\tan^{-1}x$, $dv=dx$, so $du=dx/(1+x^2)$ and $v=x$. Then

$$
\int\tan^{-1}x dx=x\tan^{-1}x-\int\frac{x}{1+x^2}dx
=x\tan^{-1}x-\frac12\ln(1+x^2)+C.
$$

The derivative of the denominator is $2x$, producing the factor one-half. On differentiation, the rational terms cancel. The result is valid for real $x$ because the logarithm's argument is positive.

### Cyclic working: $\int e^x\sin xdx$

Let $I=\int e^x\sin xdx$ and $J=\int e^x\cos xdx$. Parts gives $I=e^x\sin x-J$. Applying parts to $J$ gives $J=e^x\cos x+I$. Substitution gives $2I=e^x(\sin x-\cos x)$, hence

$$
I=\frac{e^x}{2}(\sin x-\cos x)+C.
$$

The integral has returned and is then solved algebraically. Continue to show how the two copies of $I$ are collected; writing only the final expression obscures the key step. Differentiation gives the original product.

## 4. Representative Worked Examples and Solutions

### Exam pattern: a logarithm alone

If the integrand is $\ln x$, deliberately expose the hidden factor one. Choose $u=\ln x$, $dv=dx$. Then $du=dx/x$, $v=x$, and

$$
\int\ln xdx=x\ln x-\int1dx=x\ln x-x+C,\qquad x>0.
$$

The decision point is to differentiate the logarithm, not to seek its antiderivative as the chosen $dv$. The check is short: differentiating $x\ln x$ gives $\ln x+1$, and the derivative of $-x$ removes the extra one. A complete answer includes the domain and the constant.

### Exam pattern: a shifted logarithm

For $\int\ln(x-1)dx$, state $x>1$ first. Choose $u=\ln(x-1)$ and $dv=dx$, so $du=dx/(x-1)$. Taking $v=x-1$ simplifies the product with $du$ to one:

$$
\int\ln(x-1)dx=(x-1)\ln(x-1)-(x-1)+C.
$$

The shift appears in both the domain and the derivative. Using $1/x$ for $du$ would be incorrect; the chain rule gives $1/(x-1)$. Differentiate the final product on $x>1$ to verify the cancellation.

### Exam pattern: a scaled trigonometric factor

For $\int x\cos(3x)dx$, choose $u=x$ and $dv=\cos(3x)dx$. Then $v=\sin(3x)/3$ and

$$
\int x\cos(3x)dx=\frac{x\sin(3x)}3+\frac{\cos(3x)}9+C.
$$

The second denominator nine is not arbitrary: one factor of three comes from the first antiderivative, and another comes from integrating sine of $3x$. Differentiate the answer to check that the sine contributions cancel. This is a high-risk coefficient pattern because the role choice is easy while the scaled integration is easy to mishandle.

### Exam pattern: a polynomial times a logarithm

For $\int x^2\ln xdx$, use $u=\ln x$, $dv=x^2dx$. Then $du=dx/x$ and $v=x^3/3$. The answer is

$$
\int x^2\ln xdx=\frac{x^3}{3}\ln x-\frac{x^3}{9}+C,\qquad x>0.
$$

The denominator nine comes from an outer factor $1/3$ and an inner integration of $x^2$, which contributes another $1/3$. A good written solution shows both, rather than jumping from the parts line directly to the result. The derivative of the product contributes $x^2/3$, canceled by the correction term.

### Exam pattern: inverse tangent times one

For $\int\tan^{-1}x dx$, choose $u=\tan^{-1}x$, $dv=dx$. The remainder is $\int x/(1+x^2)dx$, so

$$
\int\tan^{-1}x dx=x\tan^{-1}x-\frac12\ln(1+x^2)+C.
$$

The choice is effective because $u'$ and the factor $v=x$ combine into a logarithmic derivative. The chain derivative of $1+x^2$ is $2x$, so the coefficient must be one-half. A check shows the extra rational terms cancel. The answer has no real-domain restriction because $1+x^2>0$.

### Exam pattern: a definite integral

For $\int_0^1xe^xdx$, use the definite version directly. Let $u=x$, $dv=e^xdx$, so $v=e^x$, $du=dx$. Then

$$
\int_0^1xe^xdx=[xe^x]_0^1-\int_0^1e^xdx=e-(e-1)=1.
$$

The expected decision is to preserve the limits and include the boundary product. The common error is to evaluate only the upper endpoint or to forget to subtract the remaining integral. No $+C$ appears. As an independent check, the antiderivative $e^x(x-1)$ evaluates to zero at both endpoints' difference? At $x=1$ it is $0$, at $x=0$ it is $-1$, so the integral is $1$. This verifies the value and the endpoint arithmetic.

### Exam pattern: repeated polynomial reduction

For $\int x^2\sin xdx$, the first parts step gives $-x^2\cos x+2\int x\cos xdx$. The remaining integral gives $x\sin x+\cos x$. Therefore

$$
\int x^2\sin xdx=-x^2\cos x+2x\sin x+2\cos x+C.
$$

The correct decision is to continue because the power has decreased from two to one. The inner antiderivative of sine is negative cosine, which controls the sign of the first term. For checking, differentiate all terms: the extra $x\cos x$ terms cancel, as do the extra sine terms. Stopping after the first line would leave an unevaluated integral and would not be a complete answer.

### Exam pattern: cyclic return

For $I=\int e^x\sin xdx$, the first application creates $J=\int e^x\cos xdx$; the second creates $I$ again. Write both equations and solve:

$$
I=e^x\sin x-J,\qquad J=e^x\cos x+I,
$$

so $I=e^x(\sin x-\cos x)/2+C$. The decision is to stop repeating the method once the original integral has returned. Collect the two copies of $I$ before dividing. A missing factor two is the most likely error. The derivative check should leave $e^x\sin x$ after cancellation.


### Exam pattern: a scaled exponential

For $\int xe^{2x}dx$, the visible product contains a degree-one polynomial and an exponential. Differentiating $x$ removes the polynomial, so choose $u=x$, $dv=e^{2x}dx$. Record $du=dx$ and $v=e^{2x}/2$ before substituting:

$$
\int xe^{2x}dx=\frac{xe^{2x}}2-\frac12\int e^{2x}dx
=\frac{e^{2x}}4(2x-1)+C.
$$

The high-risk point is not the choice of $u$ but the coefficient from integrating the exponential twice. A concise solution should show both halves. Differentiating the result gives $xe^{2x}$ after the $e^{2x}/2$ terms cancel. Do not write $xe^{2x}-\int e^{2x}dx$; that would be missing the scale factor in $v$.

### Exam pattern: a polynomial requiring two applications

For $\int x^2e^{2x}dx$, write the first application completely: $u=x^2$, $dv=e^{2x}dx$, $du=2x dx$, $v=e^{2x}/2$. Then

$$
I=\frac{x^2e^{2x}}2-\int xe^{2x}dx.
$$

The remainder has a lower power, so continue with $u=x$ and the same exponential differential. This gives $\int xe^{2x}dx=xe^{2x}/2-e^{2x}/4$. Substitution yields

$$
I=\frac{e^{2x}}4(2x^2-2x+1)+C.
$$

The decision to repeat is justified by the degree drop from two to one. The final check differentiates both the exponential and the polynomial; it should leave exactly $x^2e^{2x}$. A common incomplete response stops after the first line and leaves an unevaluated integral.

### Exam pattern: a cubic power and logarithm

For $\int x^3\ln xdx$, use $u=\ln x$ and $dv=x^3dx$. The resulting quantities are $du=dx/x$ and $v=x^4/4$, so

$$
\int x^3\ln xdx=\frac{x^4}{4}\ln x-\frac14\int x^3dx
=\frac{x^4}{4}\ln x-\frac{x^4}{16}+C.
$$

The remainder is elementary after one application, so a second parts step is not warranted. The domain is $x>0$. For a verification, differentiate the product term and note the $x^3/4$ contribution; it is canceled by the correction term. This is a useful template for recognizing when one step is enough despite a high polynomial degree.

### Exam pattern: a linear power and logarithm

For $\int x\ln xdx$, set $u=\ln x$, $dv=x dx$. Then $du=dx/x$, $v=x^2/2$, and

$$
\int x\ln xdx=\frac{x^2}{2}\ln x-\frac{x^2}{4}+C,\qquad x>0.
$$

The decision is to differentiate the logarithm and integrate the algebraic factor. In the solution, keep the factor one-half outside the remaining integral until it has been evaluated. The product derivative contributes $x/2$ in addition to the target term, and the derivative of the subtraction removes it. A common error is to put $x^2/2$ in the product term but forget that the same one-half multiplies the remaining integral.

### Exam pattern: a linear power and sine

For $\int x\sin xdx$, choose $u=x$, $dv=\sin xdx$. Then $du=dx$ and $v=-\cos x$. Hence

$$
\int x\sin xdx=-x\cos x+\int\cos xdx=-x\cos x+\sin x+C.
$$

The first product is negative because the antiderivative of sine is negative cosine. The second term is positive because the formula subtracts the negative $v$. A reliable sign check differentiates the whole answer: $(-x\cos x)'=-\cos x+x\sin x$, while $(\sin x)'=\cos x$. Only $x\sin x$ remains. This sign pattern is different from $\int x\cos xdx$ and should not be copied by analogy without recalculating the antiderivative.

### Exam pattern: a quadratic power and cosine

For $\int x^2\cos xdx$, the first step yields $x^2\sin x-2\int x\sin xdx$. The remaining integral is $-x\cos x+\sin x$, so

$$
\int x^2\cos xdx=x^2\sin x+2x\cos x-2\sin x+C.
$$

The examination decision is to repeat because the remaining polynomial degree has fallen to one. Keep the factor two outside the second integral. When checking, differentiation of the product terms creates $2x\sin x$ and $-2x\sin x$, while the cosine terms from the last two pieces cancel. If the coefficient two is omitted, the cross terms will not cancel, which makes the derivative check an effective diagnostic.

### Exam pattern: a squared logarithm

For $\int(\ln x)^2dx$, choose $u=(\ln x)^2$ and $dv=dx$. Then $du=2\ln xdx/x$ and $v=x$. One application gives $x(\ln x)^2-2\int\ln xdx$, and therefore

$$
\int(\ln x)^2dx=x(\ln x)^2-2x\ln x+2x+C,
\qquad x>0.
$$

The key chain-rule factor is $2\ln x$, not merely $1/x$. The remaining logarithm integral is known and should be completed. A correct verification differentiates all three terms: the two terms in $\ln x$ cancel, and the constant derivative contributions cancel. This check also catches a missing factor of two in the first reduction.

### Exam pattern: a logarithm over a square

For $\int(\ln x)/x^2dx$, set $u=\ln x$ and $dv=x^{-2}dx$. Then $du=dx/x$, $v=-1/x$, and

$$
\int\frac{\ln x}{x^2}dx=-\frac{\ln x}{x}+\int x^{-2}dx
=-\frac{\ln x+1}{x}+C,
\qquad x>0.
$$

The integral of $x^{-2}$ is negative, so the final correction is negative. The method contains an outer subtraction and a negative $v$; track both before simplifying. Differentiation of the final quotient should recover $\ln x/x^2$. Do not treat the power $x^{-2}$ as though it integrated to a logarithm; the logarithmic exception is exponent negative one.

### Exam pattern: a logarithm over a cubic power

For $\int x^{-3}\ln xdx$, choose $u=\ln x$ and $dv=x^{-3}dx$. Then $v=-1/(2x^2)$ and $du=dx/x$, giving

$$
\int x^{-3}\ln xdx=-\frac{\ln x}{2x^2}-\frac{1}{4x^2}+C,
\qquad x>0.
$$

The steps are: integrate the power using the power rule, multiply $v$ by $u$, form $vdu$, and evaluate the remaining power integral. A denominator of four appears in the correction because one-half is already outside the remaining integral and another one-half comes from integrating $x^{-3}$. Combining the terms is optional. Keeping them separate makes the coefficient traceable and simplifies checking.

### Exam pattern: a logarithm divided by its variable

For $I=\int(\ln x)/x dx$, on $x>0$ take $u=\ln x$ and $dv=dx/x$. Then $du=dx/x$ and $v=\ln x$, so the parts equation is $I=(\ln x)^2-I$. Collecting gives

$$
I=\frac12(\ln x)^2+C.
$$

This is a cyclic return: the same integral appears on the right, and the correct action is to solve the equation rather than apply parts again. The factor one-half comes from collecting the two copies. Differentiation gives $\ln x/x$. The domain remains positive. This example tests recognition of a cyclic structure in a logarithmic setting rather than an exponential-trigonometric one.

### Exam pattern: $x$ times inverse tangent

For $\int x\tan^{-1}x dx$, choose $u=\tan^{-1}x$ and $dv=x dx$. Then $du=dx/(1+x^2)$ and $v=x^2/2$, hence

$$
\int x\tan^{-1}x dx=\frac{x^2}{2}\tan^{-1}x-\frac12\int\frac{x^2}{1+x^2}dx
=\frac{x^2+1}{2}\tan^{-1}x-\frac{x}{2}+C.
$$

The remainder is not a logarithmic derivative immediately. First rewrite $x^2/(1+x^2)=1-1/(1+x^2)$. This algebraic split is the key follow-up. Differentiating the final result gives $x\tan^{-1}x$ because the inverse-tangent terms created by the product derivative cancel the derivative of the remaining terms. The answer is defined for all real $x$.

### Exam pattern: definite logarithmic limits

For $\int_1^e\ln xdx$, use $u=\ln x$, $dv=dx$ in the definite formula. Then

$$
\int_1^e\ln xdx=[x\ln x]_1^e-\int_1^e1dx=e-(e-1)=1.
$$

The upper boundary product is $e$, and the lower boundary product is zero. The remaining integral is $e-1$ and is subtracted. This is a compact example where the boundary term alone is not the value of the original integral. There is no $+C$. A complete line should show both the bracket and the remaining definite integral before simplifying.

### Exam pattern: endpoint values for a trigonometric product

For $\int_0^{\pi/2}x\cos xdx$, an antiderivative is $x\sin x+\cos x$. Thus

$$
\int_0^{\pi/2}x\cos xdx=[x\sin x+\cos x]_0^{\pi/2}=\frac{\pi}{2}-1.
$$

The lower endpoint contributes one through the cosine term; it cannot be ignored merely because $x=0$. A direct definite parts calculation gives $[x\sin x]_0^{\pi/2}-\int_0^{\pi/2}\sin xdx$, which evaluates to the same value. This second route is useful if a solution appears to have a sign discrepancy: compare the endpoint and remaining-integral contributions separately.


### Exam pattern: a cubic power beside a simple exponential

Consider $\int x^3e^x dx$. A power of degree three is a cue that repeated parts will be needed. Put $u=x^3$, $dv=e^x dx$. The first step is $x^3e^x-3\int x^2e^x dx$. Applying parts to the new integral produces $\int x^2e^x dx=x^2e^x-2\int xe^x dx$, and the remaining linear-power integral is $xe^x-e^x$. Back-substitution gives

$$
\int x^3e^x dx=e^x(x^3-3x^2+6x-6)+C.
$$

The decision to repeat is justified by the falling powers three, two, one, zero. Keep each coefficient generated by differentiation: the sequence of multipliers is three, two, one. A derivative check differentiates both the exponential and the polynomial; all lower-degree contributions cancel. Do not write a tabular array unless the course method explicitly permits it; the displayed repeated identities already show where every term comes from.

### Exam pattern: a scaled cyclic integral

For $I=\int e^{2x}\sin xdx$, the integral returns after two applications, but the scale factor changes the algebra. Let $J=\int e^{2x}\cos xdx$. Parts gives

$$
I=\frac12e^{2x}\sin x-\frac12J,
\qquad
J=\frac12e^{2x}\cos x+\frac12I.
$$

Substitute the second equation into the first and collect the two half-scaled copies of $I$. This yields

$$
I=\frac{e^{2x}}5(2\sin x-\cos x)+C.
$$

The denominator five is produced by collecting coefficients, not by guessing a pattern. A frequent mistake is to reuse the unit-exponential result without accounting for the two factors of one-half. The derivative check should leave $e^{2x}\sin x$. If the algebra does not return the same integral with a solvable coefficient, the cycle has not yet been handled correctly.

### Exam pattern: a quadratic power times inverse tangent

For $\int x^2\tan^{-1}x dx$, take $u=\tan^{-1}x$ and $dv=x^2dx$. Then $du=dx/(1+x^2)$ and $v=x^3/3$. The parts step is

$$
\int x^2\tan^{-1}x dx=\frac{x^3}{3}\tan^{-1}x-\frac13\int\frac{x^3}{1+x^2}dx.
$$

The remainder needs an algebraic rewrite: $x^3/(1+x^2)=x-x/(1+x^2)$. Integrating those terms gives $x^2/2-\tfrac12\ln(1+x^2)$, so

$$
\int x^2\tan^{-1}x dx=\frac{x^3}{3}\tan^{-1}x-\frac{x^2}{6}+\frac16\ln(1+x^2)+C.
$$

The selection of $u$ follows the inverse-trig cue, but the integral is not finished until the rational remainder is simplified. Differentiation confirms cancellation of the terms involving $x/(1+x^2)$. The answer is defined for all real $x$.

### Exam pattern: a definite power-logarithm product

Evaluate $\int_1^2x\ln xdx$. Choose $u=\ln x$, $dv=x dx$. The antiderivative is $x^2\ln x/2-x^2/4$, so

$$
\int_1^2x\ln xdx=\left[\frac{x^2}{2}\ln x-\frac{x^2}{4}\right]_1^2=2\ln2-\frac34.
$$

Both endpoints are positive, so the logarithm is defined throughout the interval. At the lower endpoint, the logarithmic product vanishes but the polynomial correction does not; its value is $-1/4$ and must be subtracted. This is a useful endpoint check because a learner may incorrectly substitute only the upper limit. There is no arbitrary constant in the final definite value.

### Exam pattern: a definite power-sine product

For $\int_0^{\pi}x\sin xdx$, integration by parts with $u=x$ and $dv=\sin xdx$ gives the antiderivative $-x\cos x+\sin x$. Therefore

$$
\int_0^{\pi}x\sin xdx=[-x\cos x+\sin x]_0^{\pi}=\pi.
$$

At the upper endpoint, $-\pi\cos\pi=\pi$ and the sine term is zero. At the lower endpoint both terms are zero. The result illustrates that the sign of the first product is governed by $v=-\cos x$, not by a remembered cosine pattern. If a candidate answer were $x\cos x+\sin x$, differentiating it would fail to reproduce $x\sin x$, exposing the sign error immediately.

### Exam pattern: an endpoint-safe logarithm integral

For $\int_1^e\ln xdx$, both endpoints lie in the logarithm's domain. Parts with $u=\ln x$ and $dv=dx$ gives

$$
\int_1^e\ln xdx=[x\ln x]_1^e-\int_1^e1dx=e-(e-1)=1.
$$

The setup includes the boundary product and the remaining integral. The lower product equals zero because $\ln1=0$, but the remaining interval length is $e-1$ and still contributes. This is a concise test of whether a student is applying the definite formula or merely evaluating the boundary product. If an endpoint were zero, the logarithm would not be defined there and this ordinary calculation could not be copied without further analysis.

### Exam pattern: a logarithmic cycle with definite endpoints

The indefinite pattern $I=\int\ln x/x dx$ returns the original integral after parts. With $u=\ln x$ and $dv=dx/x$, both $du$ and $v$ involve the logarithm, so $I=(\ln x)^2-I$. Therefore $I=(\ln x)^2/2+C$. On $[1,e]$, the definite value is $1/2$. This question tests two separate steps: recognizing the cycle and collecting the repeated integral. It also checks the domain because the interval is positive. Do not treat the appearance of the original integral as a reason to stop; it is the cue to solve algebraically.

### Exam pattern: a definite cosine product with a nonzero lower term

For $\int_0^{\pi/2}x\cos xdx$, the antiderivative $x\sin x+\cos x$ gives $\pi/2-1$. The lower value is one, even though its product contribution is zero. A second derivation through the definite parts formula gives $[x\sin x]_0^{\pi/2}-\int_0^{\pi/2}\sin xdx=\pi/2-(1-0)$, the same result. When a numerical or exact answer differs between these routes, inspect the lower endpoint first. This comparison checks the same integral in two equivalent formats without introducing another technique.

### Diagnose a missing chain factor

Suppose a solution to $\int xe^{2x}dx$ writes $v=e^{2x}$. The stated $v$ is not an antiderivative of $e^{2x}$ because its derivative is $2e^{2x}$. The correction is $v=e^{2x}/2$. Replacing $v$ changes both the product term and the remaining integral. The final derivative check would otherwise produce a doubled exponential contribution. This is a precise way to diagnose a coefficient error: verify the differential pair before simplifying the whole answer.

### Diagnose a sign lost in the trigonometric antiderivative

If a solution to $\int x\sin xdx$ uses $v=\cos x$, the error occurs before integration by parts is applied because $(\cos x)'=-\sin x$. The correct antiderivative is $v=-\cos x$. With the correct choice, the outer subtraction then changes the sign of the remaining cosine integral. The final expression is $-x\cos x+\sin x+C$. Differentiation distinguishes the two possibilities immediately. This diagnosis is more useful than merely marking a final sign as wrong because it identifies the exact derivative fact that caused it.

### Diagnose an overclaim from LIATE

A solution may say, “LIATE requires the logarithm to be $u$.” That statement overstates the mnemonic. A valid mathematical explanation is that choosing $u=\ln x$ and $dv=dx$ yields $du=dx/x$ and $v=x$, leaving an elementary integral. The choice is effective because the new integral is simpler. LIATE can be named as a cue, but the resulting differential and integral provide the justification. In a product where the suggested $dv$ has no accessible antiderivative, the mnemonic does not make the choice usable.

### Diagnose an incomplete parts step

For $\int x^2\cos xdx$, the line $x^2\sin x-2\int x\sin xdx$ is a correct intermediate identity. It is not a completed evaluation because an integral remains. A complete answer continues with parts on that remaining integral and then substitutes the result back. If the task explicitly asks only for the first application, the intermediate line is enough; otherwise, leaving it unevaluated fails to answer the integral. The distinction is about the stated task, not about whether the first line is algebraically correct.

### Diagnose a missing domain

A final answer for $\int\ln(x-1)dx$ should be stated for $x>1$. The antiderivative formula $(x-1)\ln(x-1)-(x-1)+C$ is differentiated on that interval. Omitting the domain makes the answer appear to cover values where the original real logarithm is undefined. The issue is not repaired by adding an absolute value to the final logarithm unless the original integrand is also changed; $\ln(x-1)$ and $\ln|x-1|$ are not the same given function on all real intervals.

### Diagnose an endpoint omission

In a definite problem, the notation $[F(x)]_a^b$ means $F(b)-F(a)$. Replacing it by $F(b)$ drops a required term. For $\int_0^{\pi/2}x\cos xdx$, the lower value of $x\sin x+\cos x$ is one, so ignoring it changes the correct answer from $\pi/2-1$ to $\pi/2$. Write both evaluations on separate lines when an endpoint has a nonzero trigonometric term. This is a local, easily preventable error.

### Diagnose an unnecessary constant

If the task is $\int_a^b u\,dv$, an arbitrary $+C$ should not appear in the final number. The definite formula already uses endpoints, and any constant in an antiderivative cancels between them. Conversely, an indefinite result such as $x\ln x-x$ should include $+C$ to represent the full family. The symbol is not a cosmetic convention; it distinguishes a value from a family of antiderivatives.

### A specific solution checklist

Before submitting a parts solution, check the following items against the displayed algebra. The roles must satisfy $u\,dv$ equal to the original integrand times $dx$. The displayed $du$ must be the derivative of $u$, and $v$ must differentiate to the selected $dv/dx$. The product term is $uv$, and the new integral is subtracted. If the remainder is still present, either reduce it further or identify and solve a cycle. For a definite problem, evaluate upper minus lower completely. For an indefinite result, include one final constant. State the real domain when a logarithm occurs. Finally, differentiate the answer and check that all additional product-rule terms cancel.

Each checklist item corresponds to a predictable failure point rather than general exam advice. The role check catches a decomposition that does not reproduce the integrand. The differential checks catch chain factors. The subtraction check catches signs. The termination check catches unfinished or cyclic work. Endpoint and domain checks ensure the formula applies to the actual interval. Differentiation checks the complete result. Practicing these actions on the examples above is more useful than memorizing a long list of unconnected warnings.


### Exam pattern: the companion cyclic cosine integral

For $J=\int e^x\cos xdx$, use $u=\cos x$ and $dv=e^x dx$. This gives $J=e^x\cos x+I$, where $I=\int e^x\sin xdx$. The sine integral has already produced $I=e^x\sin x-J$. Substituting and collecting gives

$$
2J=e^x(\sin x+\cos x),\qquad J=\frac{e^x}{2}(\sin x+\cos x)+C.
$$

This is the companion to the sine result, but it should be derived rather than recalled from memory because a sign changes with the derivative of cosine. Differentiate the final answer: the derivative terms from differentiating sine and cosine cancel one another, while the exponential derivative leaves cosine. This check is an effective way to distinguish the companion result from the sine integral's formula.

### Exam pattern: a definite quadratic-cosine product

Evaluate $\int_0^1x^2\cos xdx$. The antiderivative is $x^2\sin x+2x\cos x-2\sin x$. At the upper endpoint it becomes $2\cos1-\sin1$; at zero every term vanishes. Thus

$$
\int_0^1x^2\cos xdx=2\cos1-\sin1.
$$

A complete route first shows both parts applications, then evaluates the antiderivative. The endpoint check is unusually simple at zero because the polynomial and sine factors remove all terms, but that should be verified term by term rather than assumed. The derivative check for the antiderivative must still be done before evaluation if the repeated signs are uncertain. This example tests both repeated reduction and definite endpoint handling in one calculation.

### Exam pattern: a definite quadratic-logarithm product

For $\int_1^2x^2\ln xdx$, use $u=\ln x$, $dv=x^2dx$. The antiderivative is $x^3\ln x/3-x^3/9$. Therefore

$$
\int_1^2x^2\ln xdx=\left[\frac{x^3}{3}\ln x-\frac{x^3}{9}\right]_1^2
=\frac83\ln2-\frac79.
$$

At the lower endpoint, the logarithmic product is zero but the power correction equals $-1/9$; subtracting that lower value contributes $+1/9$. A common endpoint error would produce $8\ln2/3-8/9$ by ignoring the lower correction. Since both limits are positive, the real logarithm is defined throughout. The result is a number and has no $+C$.

### Exam pattern: a cubic power and exponential

For $\int x^3e^x dx$, use $u=x^3$ and $dv=e^xdx$. Each application lowers the power: first $x^3e^x-3\int x^2e^xdx$, then the remaining quadratic, then the linear term. Continuing to the constant-power integral gives

$$
\int x^3e^x dx=e^x(x^3-3x^2+6x-6)+C.
$$

The coefficients alternate in sign and grow through the accumulated products from differentiation; they are not simply the powers three, two, one copied into the answer. A safe solution writes each recursive line and substitutes only after the terminal integral is reached. Differentiating the result gives the target because derivative contributions from each lower-degree term cancel successively. This illustrates why a repeated application needs a clear stopping condition.

### Exam pattern: deciding when a cycle is solvable

A cyclic method is useful only if the repeated integral can be isolated. For the exponential-trigonometric pair, two applications return the original integral with coefficient one, so the equation has a nonzero coefficient after collecting terms. For $\int(\ln x)/x dx$, the same structure gives $I=(\ln x)^2-I$, which also has a nonzero coefficient of $I$ after rearrangement. In a written solution, do not merely say “it is cyclic.” Display the equation and show the coefficient after moving terms. If an unknown cancels to zero, that application has not determined the integral and the choice must be reconsidered. In the standard examples here, the coefficient is two and the division is legitimate.

A useful contrast is a polynomial reduction, where the integral does not return and no algebraic cycle is solved. There, the proof of completion is the sequence of decreasing powers ending in an elementary integral. Naming which of these two mechanisms is operating helps avoid the common mistake of treating every second application as if it were cyclic. The final solution should either terminate through a simpler base integral or explicitly solve the returned unknown.

### A practical way to show the decision without overexplaining

A precise solution can justify its choice in one sentence, then spend its working on the actual algebra. For $x^3\ln x$, say that differentiating the logarithm removes it and leaves a power integral. For $x^2e^{2x}$, say that repeated differentiation lowers the polynomial degree. For $e^x\sin x$, say that the second application returns the original integral, so it will be solved algebraically. These are three different reasons for applying the same identity. A generic statement that “LIATE says so” does not distinguish them and does not verify the new integral.

Likewise, a final check should correspond to the form of the answer. For a polynomial-exponential result, differentiate the exponential and the polynomial separately and verify the lower-degree cancellations. For a trigonometric product, check the sign of each sine or cosine derivative. For a logarithm, check the domain and the chain-rule factor. For a definite problem, evaluate both endpoints. These targeted checks are quick because they focus on the parts that actually generated the answer.


### Exam pattern: a definite repeated trigonometric reduction

Evaluate $\int_0^1x^2\sin xdx$. Repeated parts gives the antiderivative $-x^2\cos x+2x\sin x+2\cos x$. At the upper endpoint it is $-\cos1+2\sin1+2\cos1=\cos1+2\sin1$. At zero it is two. Therefore

$$
\int_0^1x^2\sin xdx=\cos1+2\sin1-2.
$$

The lower value does not vanish even though terms with a factor $x$ do; the remaining cosine term equals two. This is a useful check of a repeated result combined with endpoint arithmetic. If a candidate answer is only the upper expression, it has omitted the lower value. If the antiderivative itself is uncertain, differentiate it first: cancellation of the $x\cos x$ and sine contributions should leave $x^2\sin x$.

### Exam pattern: simplify the remainder before another method

In the inverse-tangent calculation, the remainder $\int x/(1+x^2)dx$ should not be sent through another integration-by-parts cycle. Its numerator is one-half the derivative of the denominator, so it equals $\tfrac12\ln(1+x^2)$. The decision is to recognize the simpler exact derivative structure immediately. The same attention to the remainder is central to the original method: parts is a means of producing a tractable integral, not a command to use parts again at every line. A complete solution records the algebraic simplification and the factor one-half, then verifies it by differentiation.

### Exam pattern: organize evidence for a complete solution

For a one-step problem, the visible chain of reasoning is the decomposition, the values of $du$ and $v$, the product-rule substitution, the evaluated remainder, and the final constant or endpoint value. These steps show that the identity has been applied to the given integrand rather than guessed. For a repeated problem, include each new application and indicate why the form has become simpler. For a cyclic problem, define the unknowns and solve the resulting equations. For a definite problem, display the boundary term and the lower endpoint subtraction. For logarithms, state the real domain.

These are mathematical checkpoints, not a claim about a particular examiner's scoring scheme. A final answer alone may be correct, but it does not reveal whether the method was understood, whether a factor was accidentally lost, or whether the integral is complete. A concise line for each checkpoint is usually enough; unnecessary narration is not required. The priority is to make the decisions that affect validity visible.

### Exam pattern: final derivative check after collecting terms

For a repeated polynomial-trigonometric result, collect like terms only after all applications are complete. Then differentiate the collected expression. For example, with $\int x^2\cos xdx$, the candidate is $x^2\sin x+2x\cos x-2\sin x$. If the last coefficient were mistakenly $+2$, differentiation would produce an extra $4\cos x$ rather than canceling the cosine terms. The check pinpoints the coefficient. For a logarithmic answer, differentiate the product and correction separately; for a scaled exponential, differentiate the exponentials and confirm the inner coefficient. Matching the derivative is the final criterion for an indefinite antiderivative.

The same discipline prevents a common false shortcut in cyclic work. After collecting a returned integral, verify that the coefficient being divided by is nonzero. In the standard sine-exponential case it is two. Then differentiate the final expression. Solving an algebraic equation for an integral is valid only when that equation genuinely determines the unknown; the final derivative confirms that the obtained expression satisfies the original integrand.


### Exam pattern: a constant inside the logarithm

For $\int\ln(2x)dx$, treat the logarithm as $u$ and one as $dv/dx$. Then $du=dx/x$ and $v=x$, so

$$
\int\ln(2x)dx=x\ln(2x)-x+C,\qquad x>0.
$$

The inner factor two cancels when differentiating $\ln(2x)$, but the domain still requires $2x>0$. A strong solution shows the derivative explicitly rather than assuming it: $d[\ln(2x)]/dx=2/(2x)=1/x$. The derivative check then gives $\ln(2x)+1-1$. This problem tests chain-rule simplification and the implicit factor one in the same short calculation.

### Exam pattern: a logarithm with a negative power

For $\int x^{-3}\ln xdx$, put $u=\ln x$ and $dv=x^{-3}dx$. Then $du=dx/x$ and $v=-1/(2x^2)$. The parts result is

$$
\int x^{-3}\ln xdx=-\frac{\ln x}{2x^2}-\frac1{4x^2}+C,\qquad x>0.
$$

The power rule applies because the exponent is $-3$, not $-1$. Keep the sign in $v$ and the outer subtraction visible; together with the negative antiderivative of the remainder, these determine the final correction. Differentiating both terms recovers $x^{-3}\ln x$. This is a good audit item because the expression looks compact but contains three separate coefficient and sign decisions.

## 5. Mathematical Extensions, Limits, and Common Errors

**Choice error:** selecting $u$ only because LIATE places it earlier is insufficient. Show that $du$ is simpler and that $v$ exists. For $xe^x$, choosing $u=e^x$ instead of $x$ creates an $x^2e^x$ remainder. This is valid but counterproductive. The examiner-facing justification is the shape of the new integral, not the name of the mnemonic.

**Sign error:** the minus sign belongs to the entire remaining integral. In $\int x\sin xdx$, $v=-\cos x$, so the outer subtraction turns $-\int vdu$ into a positive cosine integral. Keep the signs visible until after substitution. A derivative check identifies whether the surplus trigonometric terms cancel or reinforce one another.

**Inner-constant error:** integrating $e^{2x}$ without $1/2$ or $\cos(3x)$ without $1/3$ invalidates every later coefficient. Verify each proposed antiderivative before using it. In repeated applications, track each factor separately; a correct final shape does not compensate for a missing scale factor.

**Incomplete repeated work:** for a degree-two polynomial product, the first application generally leaves a degree-one integral. Continue until it is elementary. For a cyclic problem, do not continue indefinitely: label the repeated integral and solve the resulting equation. These are different termination rules and should not be confused.

**Domain and endpoint error:** state $x>0$ for $\ln x$ and $x>1$ for $\ln(x-1)$. Evaluate both endpoints in a definite integral, subtracting the full lower expression. Do not apply the ordinary formula across an undefined endpoint. The inverse-tangent result is defined for all real inputs because its logarithmic argument is positive.

**Constant error:** include one $+C$ in an indefinite result and no free constant in a definite result. Intermediate constants combine into the final arbitrary constant. A derivative check confirms the family but cannot repair an omitted domain or an endpoint mistake.

A focused final check is: identify the original integrand, differentiate the proposed answer, simplify all product-rule terms, and see whether the extras cancel exactly. For a definite result, additionally recompute the boundary difference and verify the lower endpoint's sign. This check is specific to the algebra of integration by parts and is more useful than a generic instruction to review work.





