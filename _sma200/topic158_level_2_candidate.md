## 1. Foundational Concepts, Definitions, and Axioms

Integration by parts is the integral form of the product rule. It is not a separate fact detached from differentiation: it is obtained by rearranging the product rule and integrating. The method is designed for an integrand that can be expressed as a product, although one factor may be the constant function $1$. Its purpose is to transfer differentiation from one factor to another while replacing a second factor by an antiderivative. The resulting integral is useful when that transfer lowers the complexity of the problem.

Let $u=u(x)$ and $v=v(x)$ be differentiable on an interval. The product rule states

$$
(uv)'=u'v+uv'.
$$

Solving for the term $uv'$ gives

$$
uv'=(uv)'-u'v.
$$

Integrating with respect to $x$ yields

$$
\int uv'\,dx=uv-\int u'v\,dx+C.
$$

In differential notation, take $du=u'\,dx$ and $dv=v'\,dx$. The identity becomes

$$
\int u\,dv=uv-\int v\,du+C.
$$

The order of the factors in the product term is immaterial, but the roles in the remaining integral must match the differentials: the chosen $u$ is paired with $dv$ on the left, while the antiderivative $v$ is paired with $du$ on the right. Writing these roles explicitly is an effective safeguard against swapping terms accidentally.

The notation $\int u\,dv$ does not imply a new operation separate from an ordinary integral. It means integrate the product of $u$ with the differential $dv$. To use it, one must identify a function $u$ and a differential $dv$ whose product is the original integrand times $dx$. One then differentiates $u$ to get $du$ and integrates $dv$ to get $v$. Both component operations must be valid on the interval in question.

For an indefinite integral, the constant $C$ appears after the integration of the rearranged derivative. Different choices of the constant do not affect the derivative, so the answer represents a family of antiderivatives on an interval. In practice, constants arising from intermediate indefinite integrals may be absorbed into the final arbitrary constant. A clean derivation therefore carries the algebraic terms through and writes one $+C$ at the final line.

For a definite integral, the corresponding statement is

$$
\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du,
$$

where $[uv]_a^b=u(b)v(b)-u(a)v(a)$. The formula follows by integrating $(uv)'=u'v+uv'$ from $a$ to $b$ and applying the fundamental theorem of calculus to $(uv)'$. No arbitrary constant is included in this form. If the indefinite formula is used first, the constant cancels when the antiderivative is evaluated at the endpoints.

The formula is mathematically valid when the functions have the needed differentiability and integrability on the interval. A practical elementary setting is that $u$ and $v$ are continuously differentiable on a closed interval for the definite version, or differentiable on an open interval for the indefinite version, with the displayed integrals defined there. These conditions ensure that the product rule applies and that integrating the derivative of $uv$ recovers its endpoint difference or an antiderivative. If an endpoint is a singularity of the integrand, the ordinary finite-interval formula cannot be applied without treating the limiting behavior separately.

A successful choice must make the right-hand integral easier, or place the problem into a controlled repeated pattern. This is a strategic property, not part of the identity's validity. For example, either factor in $xe^x$ can be assigned to $u$ in an algebraic sense, but taking $u=x$ leaves an exponential integral, whereas taking $u=e^x$ introduces $x^2e^x$. Both satisfy the identity; only the first is efficient for elementary evaluation. This distinction separates the theorem from the choice heuristic.

LIATE is a mnemonic for an initial choice of $u$. Its categories, in the mnemonic order, are logarithmic, inverse trigonometric, algebraic, trigonometric, and exponential. It often works because differentiating a logarithm or inverse-trigonometric function can simplify it, while differentiating a nonnegative algebraic power can lower its degree. However, the mnemonic does not guarantee that the chosen $dv$ has an accessible antiderivative, nor that the remaining integral is simpler. The actual algebra must be inspected after the choice. LIATE is therefore a heuristic, not a theorem, not an axiom, and not a substitute for checking the remainder.

Several operations that look similar must be kept distinct. Differentiating $\ln x$ gives $1/x$, while integrating $x^{-1}$ gives $\ln|x|+C$; for an original real $\ln x$, the interval is already restricted to $x>0$. Integrating $e^{2x}$ requires a factor $1/2$. Integrating $\cos(3x)$ requires a factor $1/3$. These constants follow from reversing the chain rule, and they remain important when integration by parts is repeated. The final result should be verified by differentiating it, which checks both these factors and the product-rule cancellations.

## 2. Theorems, Lemmas, and Analytical Properties

**Integration-by-parts theorem, indefinite form.** Let $u$ and $v$ be differentiable functions on an interval $I$. If the relevant antiderivatives are defined on $I$, then

$$
\int_I u(x)v'(x)\,dx=u(x)v(x)-\int_I v(x)u'(x)\,dx+C.
$$

Equivalently, writing $dv=v'(x)dx$ and $du=u'(x)dx$,

$$
\int u\,dv=uv-\int v\,du+C.
$$

To prove the statement, apply the product rule to $uv$, rearrange to isolate $uv'$, and integrate. The identity follows directly. There is no extra hypothesis about the types of functions named in LIATE. The functions can be chosen from any family for which the displayed differentiations and integrations are meaningful.

**Integration-by-parts theorem, definite form.** If $u$ and $v$ are continuously differentiable on $[a,b]$, then

$$
\int_a^b u(x)v'(x)\,dx=u(b)v(b)-u(a)v(a)-\int_a^b v(x)u'(x)\,dx.
$$

The proof is the same rearrangement followed by definite integration. The fundamental theorem gives $\int_a^b (uv)'dx=(uv)(b)-(uv)(a)$. This derivation explains the order and sign of the boundary contribution: upper value minus lower value, followed by subtraction of the remaining integral.

**Antiderivative equivalence.** If $F'=uv'$ and $G'=vu'$, the derivative of $uv-G$ is $u'v+uv'-vu'=uv'$. Thus $uv-G$ is an antiderivative of the original integrand. This direct derivative check is also a proof of the indefinite formula once an antiderivative for the remaining integral is known. Any two antiderivatives of the same continuous function on an interval differ by a constant, so the result includes a single arbitrary $C$.

**Choice principle.** The theorem permits any valid decomposition of the integrand, but the method is useful only when the new integral is manageable. A convenient decision sequence is: identify candidate $u$ and $dv$; compute $du$ and $v$; form $v\,du$; compare the new integral with the original. If the new form is simpler, proceed. If it is more complicated, reverse the roles or choose another representation. LIATE provides a first trial for products involving the listed categories, but this comparison is the actual decision rule.

The mnemonic's limitations are visible in the integral $\int\ln x\,dx$. The product is $\ln x$ times $1$. Taking $u=\ln x$ makes $du=dx/x$, and taking $dv=dx$ makes $v=x$. The remainder becomes $\int 1\,dx$, which is elementary. Trying to integrate the logarithm as $dv$ would require the original integral before the formula could be used, which is circular. In contrast, a categorical mnemonic cannot resolve every product if integrating the proposed $dv$ is not straightforward. It must be supplemented by the concrete antiderivative test.

**Repeated application.** Integration by parts may be applied again to its remaining integral. For $x^n$ multiplied by an exponential or a trigonometric function, differentiating the polynomial reduces its degree. Repetition terminates after finitely many steps when the degree reaches zero. The result is a finite sum of products. For example, applying parts twice to $x^2e^{2x}$ produces an exponential multiplied by a quadratic polynomial. Each step must preserve the coefficient created by integrating the exponential.

For a logarithm multiplied by a polynomial, repeated application may reduce the power of the logarithm. In $\int x^3(\ln x)^2dx$, differentiating $(\ln x)^2$ gives $2\ln x/x$, so the remaining integral contains one logarithm rather than two. A second use can then reduce it to a power integral. Repetition is justified because the relevant complexity measure, the logarithm exponent, decreases; it should not be continued without identifying such progress.

**Cyclic application.** Some integrals return to the original integral after two applications. For $I=\int e^x\sin x\,dx$, the first application creates $J=\int e^x\cos x\,dx$, and the second expresses $J$ in terms of $I$. The resulting algebraic equation can be solved for $I$. This is not a failure of the method: the original unknown has reappeared with a coefficient that can be moved to the other side. The cycle should be named and solved rather than expanded indefinitely.

**Logarithmic formula.** On $x>0$,

$$
\int\ln x\,dx=x\ln x-x+C.
$$

The proof treats $\ln x$ as $u$ and $1$ as $dv/dx$. Then $du=dx/x$ and $v=x$, so the remainder is $\int1dx$. The restriction $x>0$ is inherited from the real logarithm. The formula can be differentiated directly: $(x\ln x-x)'=\ln x+1-1=\ln x$.

**Inverse-tangent example.** The exercise $\int\tan^{-1}x\,dx$ uses $u=\tan^{-1}x$ and $dv=dx$. Since $(\tan^{-1}x)'=1/(1+x^2)$, the remaining integral is $\int x/(1+x^2)dx$. The derivative of $1+x^2$ is $2x$, giving

$$
\int\tan^{-1}x\,dx=x\tan^{-1}x-\frac12\ln(1+x^2)+C.
$$

The logarithm has positive argument for all real $x$. Differentiation confirms the result: the derivative of $x\tan^{-1}x$ includes an additional $x/(1+x^2)$ term, which is canceled by differentiating the logarithmic term.

A method-selection mnemonic does not alter any of these results. LIATE may suggest a choice for the inverse-tangent integral because inverse trigonometric functions precede the constant factor, but the proof still depends on the derivative and the manageable remainder. If the resulting integral were not easier, LIATE alone would not rescue the method.

**Domain and constants.** Every identity is interpreted on an interval where the functions and their derivatives exist. For $\ln(x-1)$, the real domain is $x>1$. For $\ln x$, it is $x>0$. If the interval is connected, one arbitrary constant describes all antiderivatives there. If a domain has multiple disconnected pieces, the constant may be chosen independently on each component; elementary answers usually state the formula on the natural domain and use $+C$ on any one interval. A definite formula requires endpoints where the functions are defined and the integrals are ordinary finite integrals.

The constants from inner functions also follow from differentiation. For $e^{2x}$, $d(e^{2x}/2)/dx=e^{2x}$. For $\sin(3x)/3$, differentiating gives $\cos(3x)$. These coefficients must be preserved through repeated application. A result can have the correct shape and still be wrong if any such multiplier is omitted.


**A reduction relation for logarithmic powers.** Fix an integer $n\geq0$ and let $L_m=\int x^n(\ln x)^m dx$ on $x>0$. For $m\geq1$, choose $u=(\ln x)^m$ and $dv=x^n dx$. Then $du=m(\ln x)^{m-1}dx/x$ and $v=x^{n+1}/(n+1)$. Therefore

$$
L_m=\frac{x^{n+1}}{n+1}(\ln x)^m-\frac{m}{n+1}L_{m-1}.
$$

The exponent of the logarithm drops by one. The base case is $L_0=x^{n+1}/(n+1)+C$. Thus every nonnegative integer logarithm power paired with a nonnegative integer power of $x$ can be reduced in finitely many parts steps. For $n=0,m=1$, the relation gives $\int\ln xdx=x\ln x-L_0=x\ln x-x+C$. For $n=0,m=2$, it gives $\int(\ln x)^2dx=x(\ln x)^2-2L_1$, which recovers the squared-logarithm result. The recurrence explains why repeated application is controlled rather than arbitrary: the nonnegative integer $m$ strictly decreases at every step.

A related closed expression follows by repeatedly expanding the recurrence:

$$
L_m=\frac{x^{n+1}}{n+1}\left[(\ln x)^m-\frac{m}{n+1}(\ln x)^{m-1}+\frac{m(m-1)}{(n+1)^2}(\ln x)^{m-2}-\cdots\right]+C.
$$

The finite expansion ends with a constant power of $\ln x$. It is a consequence of repeated integration by parts, not a separate formula to memorize. For a first application, the recurrence form is safer because it makes the role of each intermediate integral visible and reduces the chance of losing a factorial or a denominator.

**A reduction relation for a polynomial times an exponential.** Let $a\ne0$ and define $E_n=\int x^n e^{ax}dx$ for a nonnegative integer $n$. The base case is $E_0=e^{ax}/a+C$. For $n\geq1$, choose $u=x^n$ and $dv=e^{ax}dx$. Then $du=nx^{n-1}dx$ and $v=e^{ax}/a$, so

$$
E_n=\frac{x^ne^{ax}}a-\frac{n}{a}E_{n-1}.
$$

The polynomial exponent drops by one, and after finitely many steps only $E_0$ remains. For $n=2$ and $a=2$, the relation gives $E_2=x^2e^{2x}/2-E_1$, then $E_1=xe^{2x}/2-E_0/2$, and $E_0=e^{2x}/2$. Collecting produces $e^{2x}(x^2/2-x/2+1/4)$. This agrees with $e^{2x}(2x^2-2x+1)/4$. The recurrence makes the origin of each coefficient explicit and allows a derivative check of the final polynomial factor.

**Alternating reductions for sine and cosine.** For $b\ne0$, define $S_n=\int x^n\sin(bx)dx$ and $C_n=\int x^n\cos(bx)dx$. Choosing the power as $u$ gives, for $n\geq1$,

$$
S_n=-\frac{x^n\cos(bx)}b+\frac{n}{b}C_{n-1},\qquad
C_n=\frac{x^n\sin(bx)}b-\frac{n}{b}S_{n-1}.
$$

Each relation lowers the power but switches between sine and cosine. For $n=2$ and $b=1$, the two applications yield the finite expression for $\int x^2\cos xdx$; the chain terminates at the elementary integrals of sine or cosine. For an exam or a written derivation, it is clearer to show the two actual applications than to invoke a table that has not been derived. The recurrence is simply a compressed statement of the product-rule identity used repeatedly.

**Why constants combine and domains matter.** If the calculation is carried out on a connected interval where the functions are differentiable, two antiderivatives of the same integrand differ by a constant. Consequently constants introduced during intermediate indefinite integrations can be combined with the final $C$. A derivation may omit repeated symbols for these intermediate constants, provided it states the one arbitrary constant in the final family. In a definite integral, endpoint evaluation removes any constant because $(F+C)(b)-(F+C)(a)=F(b)-F(a)$.

The interval must be selected before applying these statements. For powers and exponentials appearing in the examples, the real functions are defined across the real line. A logarithmic factor imposes a restriction: $\ln x$ requires $x>0$, $\ln(x-1)$ requires $x>1$, and $\ln(2x)$ requires $x>0$. The inverse-tangent function is defined for all real $x$, and $1+x^2$ is strictly positive, so the resulting logarithm has no additional restriction. If a definite endpoint is outside the domain or if the integrand is singular at an endpoint, the ordinary finite-interval theorem's hypotheses are not satisfied there. The endpoint must not simply be substituted into the formula.

A formula can be checked at two levels. First, verify the local choice: the derivative of the proposed $v$ must equal the selected density in $dv$, and the derivative of $u$ must equal the displayed $du$. Second, differentiate the final antiderivative and confirm that all extra terms cancel. The first check catches errors before they spread through a repeated calculation; the second verifies the complete answer. In a definite problem, perform the endpoint subtraction only after the antiderivative or boundary formula is complete.

## 3. Formal Proofs, Derivations, and Methods

To derive the formula with explicit differentials, start from

$$
d(uv)=u\,dv+v\,du.
$$

Rearrange to isolate the first term:

$$
u\,dv=d(uv)-v\,du.
$$

Integrating both sides gives

$$
\int u\,dv=uv-\int v\,du+C.
$$

This compact form is equivalent to the derivative form because $du=u' dx$ and $dv=v' dx$. The minus sign is forced by the rearrangement; it is not a convention that can be changed to suit a particular example.

For a definite integral, integrate the same differential identity from $a$ to $b$:

$$
\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du.
$$

Here $[uv]_a^b$ means $(uv)(b)-(uv)(a)$. An equivalent proof begins with the fundamental theorem applied to $uv$:

$$
[uv]_a^b=\int_a^b (uv)'dx=\int_a^b u\,dv+\int_a^b v\,du.
$$

Rearranging gives the stated result. This proof shows why the definite formula has no free constant and why endpoint subtraction is part of the formula itself.

A typical application is best written in a deliberate order. First state the integral and the choices of $u$ and $dv$. Next display $du$ and $v$. Then write the substitution into $uv-\int v\,du$. Only after this identity is visible should one evaluate the remaining integral and simplify. That order is particularly valuable when $v$ is negative or when the antiderivative introduces a numerical factor.

For $\int x\cos x\,dx$, let $u=x$, $dv=\cos x\,dx$, $du=dx$, and $v=\sin x$. Then

$$
\int x\cos x\,dx=x\sin x-\int\sin x\,dx=x\sin x+\cos x+C.
$$

The final sign is positive because $\int\sin x dx=-\cos x$. Differentiate the result:

$$
(x\sin x+\cos x)'=\sin x+x\cos x-\sin x=x\cos x.
$$

The verification is exact and exhibits the cancellation that the product-rule derivation predicts.

For $\int x^3\ln x\,dx$, choose $u=\ln x$ and $dv=x^3dx$. Thus $du=dx/x$ and $v=x^4/4$. The remainder is

$$
\int v\,du=\int\frac{x^4}{4}\frac{dx}{x}=\frac14\int x^3dx=\frac{x^4}{16}.
$$

Consequently

$$
\int x^3\ln x\,dx=\frac{x^4}{4}\ln x-\frac{x^4}{16}+C.
$$

The derivative of the first term is $x^3\ln x+x^3/4$, and the derivative of the second term is $-x^3/4$. Their sum is precisely $x^3\ln x$. This check is also a way to confirm that the factor $1/4$ from $v$ and the factor $1/4$ from integrating $x^3$ have both been included.

For $\int x^2e^{2x}dx$, choose $u=x^2$ and $dv=e^{2x}dx$. The differential pair is $du=2x dx$, $v=e^{2x}/2$. Hence

$$
I=\frac{x^2e^{2x}}2-\int xe^{2x}dx.
$$

For the remaining integral, set $u=x$, $dv=e^{2x}dx$, obtaining

$$
\int xe^{2x}dx=\frac{xe^{2x}}2-\frac{e^{2x}}4+C.
$$

Substituting this expression into the equation for $I$ gives

$$
I=\frac{x^2e^{2x}}2-\frac{xe^{2x}}2+\frac{e^{2x}}4+C
=\frac{e^{2x}}4(2x^2-2x+1)+C.
$$

The repeated structure can be checked by differentiating the factored form. The derivative is the exponential times a polynomial plus the exponential times the derivative of that polynomial. The latter terms cancel all but the original $x^2e^{2x}$ term. The factors of one-half and one-quarter are consequences of integrating $e^{2x}$ at successive steps.

For $\int x^2\cos x\,dx$, first apply parts with $u=x^2$, $dv=\cos x dx$. The result is

$$
\int x^2\cos x dx=x^2\sin x-2\int x\sin x dx.
$$

For the remaining integral, choose $u=x$, $dv=\sin xdx$, so $v=-\cos x$. Then

$$
\int x\sin xdx=-x\cos x+\int\cos xdx=-x\cos x+\sin x+C.
$$

Therefore

$$
\int x^2\cos xdx=x^2\sin x+2x\cos x-2\sin x+C.
$$

Differentiating yields $2x\sin x+x^2\cos x+2\cos x-2x\sin x-2\cos x=x^2\cos x$. The cancellation verifies the repeated application and the signs.

A logarithmic power is handled by reducing its exponent. Let $I_2=\int(\ln x)^2dx$, with $x>0$. Take $u=(\ln x)^2$ and $dv=dx$. Then $du=2\ln x\,dx/x$ and $v=x$, hence

$$
I_2=x(\ln x)^2-2\int\ln xdx.
$$

Using $\int\ln xdx=x\ln x-x+C$ gives

$$
I_2=x(\ln x)^2-2x\ln x+2x+C.
$$

Differentiation yields $(\ln x)^2+2\ln x-2\ln x-2+2=(\ln x)^2$. The derivative of the squared logarithm requires the chain rule; omitting its factor $2\ln x$ invalidates the first step.

For the inverse-tangent integral, set $u=\tan^{-1}x$, $dv=dx$, so $du=dx/(1+x^2)$ and $v=x$. Then

$$
\int\tan^{-1}x dx=x\tan^{-1}x-\int\frac{x}{1+x^2}dx.
$$

Since $d(1+x^2)=2x dx$, the remaining integral is $\tfrac12\ln(1+x^2)$. The result is

$$
\int\tan^{-1}x dx=x\tan^{-1}x-\frac12\ln(1+x^2)+C.
$$

The logarithmic argument is positive for every real $x$. Differentiation gives $\tan^{-1}x+x/(1+x^2)-x/(1+x^2)=\tan^{-1}x$.

For a cyclic integral, define $I=\int e^x\sin xdx$ and $J=\int e^x\cos xdx$. Applying parts with $u=\sin x$, $dv=e^x dx$ gives $I=e^x\sin x-J$. Applying it to $J$ with $u=\cos x$, $dv=e^x dx$ gives $J=e^x\cos x+I$. Thus

$$
I=e^x\sin x-e^x\cos x-I,
$$

so

$$
I=\frac{e^x}{2}(\sin x-\cos x)+C.
$$

The constant in a displayed intermediate antiderivative can be absorbed into the final constant. The algebraic solution requires adding $I$ to both sides, not dividing by a coefficient before both occurrences have been collected.

For $\int\ln xdx$, use $u=\ln x$, $dv=dx$. Then $du=dx/x$, $v=x$, and

$$
\int\ln xdx=x\ln x-\int1dx=x\ln x-x+C.
$$

This also verifies the method when an integrand is represented as a product with a constant factor. The domain is $x>0$. If the logarithm is shifted, the chain rule changes the derivative: for $\ln(x-1)$, $du=dx/(x-1)$ and the natural domain is $x>1$.

## 4. Representative Worked Examples and Solutions

### Example 1: A logarithm of a shifted variable

Evaluate $\int\ln(x-1)dx$, where $x>1$. Choose $u=\ln(x-1)$ and $dv=dx$. Then $du=dx/(x-1)$. Choose $v=x-1$, an antiderivative of one that matches the shifted expression. Thus

$$
\int\ln(x-1)dx=(x-1)\ln(x-1)-\int (x-1)\frac{dx}{x-1}
=(x-1)\ln(x-1)-(x-1)+C.
$$

The simplification in the remaining integral is exact: the factors $x-1$ cancel. The choice $v=x-1$ rather than $x$ is permitted because both differentiate to one; their difference is a constant and therefore affects only the final integration constant. To verify, differentiate the first product. Its derivative is $\ln(x-1)+1$; subtracting the derivative of $x-1$ leaves $\ln(x-1)$. The domain is an essential part of this real-valued result.

### Example 2: A logarithm with a constant multiplier inside

Compute $\int\ln(2x)dx$ for $x>0$. With $u=\ln(2x)$ and $dv=dx$, the chain rule gives $du=dx/x$, and $v=x$. Then

$$
\int\ln(2x)dx=x\ln(2x)-\int1dx=x\ln(2x)-x+C.
$$

The derivative of $\ln(2x)$ is $(2)/(2x)=1/x$, so no extra factor of two remains in $du$. This cancellation is easy to miss if one differentiates the inside and stops before simplifying. Differentiating the answer gives $\ln(2x)+x(1/x)-1=\ln(2x)$. Both the direct chain-rule derivation and the derivative check confirm the coefficient.

### Example 3: A logarithm divided by a square

Evaluate $\int x^{-2}\ln xdx$ for $x>0$. Put $u=\ln x$ and $dv=x^{-2}dx$. Then $du=dx/x$ and $v=-x^{-1}$. The formula gives

$$
\int x^{-2}\ln xdx=-\frac{\ln x}{x}-\int\left(-\frac1x\right)\frac{dx}{x}
=-\frac{\ln x}{x}+\int x^{-2}dx.
$$

Since $\int x^{-2}dx=-x^{-1}$, the result is

$$
-\frac{\ln x+1}{x}+C.
$$

This is a useful sign audit: the outer minus in integration by parts and the negative antiderivative of $x^{-2}$ both matter. Differentiating $-(\ln x+1)x^{-1}$ gives $-(1/x)x^{-1}+ (\ln x+1)x^{-2}=\ln x/x^2$, as required.

### Example 4: A negative power and a logarithm

Find $\int x^{-3}\ln xdx$. Take $u=\ln x$, $dv=x^{-3}dx$. Then $du=dx/x$ and $v=-1/(2x^2)$. Hence

$$
\int x^{-3}\ln xdx=-\frac{\ln x}{2x^2}+\frac12\int x^{-3}dx
=-\frac{\ln x}{2x^2}-\frac1{4x^2}+C.
$$

Combining the terms gives $-(2\ln x+1)/(4x^2)+C$. The integral of $x^{-3}$ follows the power rule because its exponent is not $-1$. The logarithmic antiderivative exception occurs for $x^{-1}$, not for every negative power. This distinction helps prevent an incorrect logarithm from appearing in the second term. The answer is defined on $x>0$.

### Example 5: An inverse-tangent integral

Evaluate $\int\tan^{-1}x dx$. Put $u=\tan^{-1}x$ and $dv=dx$, so $du=dx/(1+x^2)$ and $v=x$. Then

$$
\int\tan^{-1}x dx=x\tan^{-1}x-\int\frac{x}{1+x^2}dx.
$$

Write $w=1+x^2$ mentally: $dw=2x dx$. Thus the remaining integral is $\tfrac12\ln(1+x^2)$, and

$$
\int\tan^{-1}x dx=x\tan^{-1}x-\frac12\ln(1+x^2)+C.
$$

The inverse-tangent function is defined for all real $x$; the argument $1+x^2$ of the logarithm is strictly positive. Differentiating the result gives the original inverse tangent because the two rational terms cancel. The method succeeds because the inverse-trig derivative combines with the factor $x$ from $v$ into a logarithmic derivative.

### Example 6: A repeated polynomial-trigonometric integral

Evaluate $\int x^2\sin xdx$. First choose $u=x^2$ and $dv=\sin xdx$, giving $du=2x dx$ and $v=-\cos x$. Therefore

$$
\int x^2\sin xdx=-x^2\cos x+2\int x\cos xdx.
$$

For the remaining integral, choose $u=x$, $dv=\cos xdx$. It equals $x\sin x+\cos x+C$. Consequently,

$$
\int x^2\sin xdx=-x^2\cos x+2x\sin x+2\cos x+C.
$$

This is a finite reduction: the power decreases from two to one and then to zero. A derivative check gives $-2x\cos x+x^2\sin x+2\sin x+2x\cos x-2\sin x$, leaving $x^2\sin x$. The cancellation verifies all coefficients, including the factor two carried from the first differential.

### Example 7: A definite integral with endpoint terms

Evaluate $\int_0^1 xe^x dx$. Set $u=x$, $dv=e^x dx$, so $du=dx$ and $v=e^x$. The definite formula gives

$$
\int_0^1 xe^x dx=[xe^x]_0^1-\int_0^1 e^x dx=e-(e-1)=1.
$$

The lower boundary product is zero because its factor $x$ is zero. The upper boundary product is $e$. The remaining integral is $e-1$, which must be subtracted. This result can also be found by using the antiderivative $e^x(x-1)$ and evaluating at one and zero. Both methods agree. A frequent mistake is to subtract the lower product incorrectly or to include an unnecessary $+C$ in the definite calculation.

### Example 8: A definite trigonometric integral

Compute $\int_0^{\pi/2}x\cos xdx$. From integration by parts, an antiderivative is $x\sin x+\cos x$. Therefore

$$
\int_0^{\pi/2}x\cos xdx=[x\sin x+\cos x]_0^{\pi/2}=\frac{\pi}{2}-1.
$$

The endpoint evaluation is a difference of two complete values, not just the value at the upper endpoint. At $x=0$, the product vanishes, but the cosine term equals one. At $x=\pi/2$, the product is $\pi/2$ and the cosine term vanishes. The lower value therefore accounts for the negative one. This example makes the boundary convention explicit.

### Example 9: A scaled trigonometric factor

Find $\int x\cos(3x)dx$. Choose $u=x$, $dv=\cos(3x)dx$. Then $du=dx$ and $v=\sin(3x)/3$. Thus

$$
\int x\cos(3x)dx=\frac{x\sin(3x)}3-\frac13\int\sin(3x)dx
=\frac{x\sin(3x)}3+\frac{\cos(3x)}9+C.
$$

The second integration introduces another factor of one-third. To check the result, differentiating the first term produces $\sin(3x)/3+x\cos(3x)$, and differentiating the second produces $-\sin(3x)/3$. The sine terms cancel. This example shows that a correct selection of $u$ does not remove the need to handle inner-function constants carefully.

### Example 10: A polynomial-logarithm integral

Evaluate $\int x^2\ln xdx$ for $x>0$. Take $u=\ln x$, $dv=x^2dx$. Then $du=dx/x$ and $v=x^3/3$. It follows that

$$
\int x^2\ln xdx=\frac{x^3}{3}\ln x-\frac13\int x^2dx
=\frac{x^3}{3}\ln x-\frac{x^3}{9}+C.
$$

The factor $1/3$ appears once when integrating $x^2$ and once outside the remaining integral. The remaining integrand is a power, so no second parts step is needed. Differentiating the first term yields $x^2\ln x+x^2/3$; differentiating the subtracted power term cancels the extra $x^2/3$. The domain follows from the logarithm.

### Example 11: A logarithm squared

Find $\int(\ln x)^2dx$ for $x>0$. Let $u=(\ln x)^2$ and $dv=dx$. Then $du=2\ln x\,dx/x$ and $v=x$. Therefore

$$
\int(\ln x)^2dx=x(\ln x)^2-2\int\ln xdx
=x(\ln x)^2-2x\ln x+2x+C.
$$

The first differentiation lowers the logarithm power by one. The known logarithm antiderivative finishes the remaining integral. The factor two from differentiating a square is essential. Differentiating the result gives $(\ln x)^2+2\ln x-2\ln x-2+2=(\ln x)^2$. This confirms both the reduction and its coefficients.

### Example 12: A cyclic exponential-trigonometric integral

Let $I=\int e^x\sin xdx$. Applying integration by parts with $u=\sin x$ and $dv=e^xdx$ gives $I=e^x\sin x-J$, where $J=\int e^x\cos xdx$. Applying it to $J$ with $u=\cos x$ gives $J=e^x\cos x+I$. Substitution yields

$$
I=e^x(\sin x-\cos x)-I,
\qquad I=\frac{e^x}{2}(\sin x-\cos x)+C.
$$

The repeated integral returns to the original unknown, so the remaining work is algebra. The constant is written once after solving for the family of antiderivatives. Differentiating the answer gives $e^x\sin x$ because the cross terms involving cosine cancel.


### General cyclic derivation with an exponential and a trigonometric factor

The cyclic pattern can be derived with coefficients rather than only for unit rates. Consider $I=\int e^{ax}\sin(bx)dx$ with $a\ne0$. Let $J=\int e^{ax}\cos(bx)dx$. For $I$, choose $u=\sin(bx)$ and $dv=e^{ax}dx$, so $du=b\cos(bx)dx$ and $v=e^{ax}/a$. Hence

$$
I=\frac{e^{ax}\sin(bx)}a-\frac ba J.
$$

For $J$, take $u=\cos(bx)$ with the same $dv$. Now $du=-b\sin(bx)dx$, so

$$
J=\frac{e^{ax}\cos(bx)}a+\frac ba I.
$$

Substituting the second equation into the first produces

$$
I=\frac{e^{ax}\sin(bx)}a-\frac{be^{ax}\cos(bx)}{a^2}-\frac{b^2}{a^2}I.
$$

Move the final $I$ term to the left and multiply through by $a^2/(a^2+b^2)$. The result is

$$
I=\frac{e^{ax}(a\sin(bx)-b\cos(bx))}{a^2+b^2}+C.
$$

The denominator comes from collecting the two occurrences of the unknown, not from an extra integration rule. The formula may be checked by differentiation: the derivative of the exponential contributes a multiple of $a$, and the derivatives of sine and cosine contribute multiples of $b$; the cross terms cancel and leave $e^{ax}\sin(bx)$. If $a=0$ and $b\ne0$, the integral is evaluated directly as $-\cos(bx)/b+C$; the cyclic derivation above divided by $a$ and therefore did not cover that case. This is a useful reminder to record nonzero constants before dividing by them.

### A higher inverse-tangent product

Evaluate $\int x\tan^{-1}x dx$. Choose $u=\tan^{-1}x$ and $dv=x dx$, which gives $du=dx/(1+x^2)$ and $v=x^2/2$. Therefore

$$
\int x\tan^{-1}x dx=\frac{x^2}{2}\tan^{-1}x-\frac12\int\frac{x^2}{1+x^2}dx.
$$

Rewrite the rational factor as $x^2/(1+x^2)=1-1/(1+x^2)$. Its antiderivative is $x-\tan^{-1}x$, so

$$
\int x\tan^{-1}x dx=\frac{x^2}{2}\tan^{-1}x-\frac{x}{2}+\frac12\tan^{-1}x+C
=\frac{x^2+1}{2}\tan^{-1}x-\frac{x}{2}+C.
$$

The decomposition is an algebraic simplification of the remainder, not a second application of parts. Differentiating the result gives $x\tan^{-1}x+(x^2+1)/(2(1+x^2))-1/2=x\tan^{-1}x$. The domain is all real $x$.

### A definite logarithmic integral

For $0<a<b$, the definite integration-by-parts formula can be applied to $\int_a^b\ln x dx$ with $u=\ln x$ and $dv=dx$. It yields

$$
\int_a^b\ln xdx=[x\ln x]_a^b-\int_a^b1dx
=b\ln b-a\ln a-(b-a).
$$

The restriction $a>0$ keeps the entire interval within the real logarithm's domain. Taking $a=1$ and $b=e$ gives $e\cdot1-1\cdot0-(e-1)=1$. This computation demonstrates that the lower endpoint's logarithmic product and the subtracted integral both contribute. It also distinguishes a definite value from the family of indefinite antiderivatives: no arbitrary constant is present.

### A definite integral checked in two equivalent ways

For $\int_0^1x\cos xdx$, use the definite formula directly. With $u=x$, $dv=\cos xdx$, we have $v=\sin x$ and $du=dx$. Thus

$$
\int_0^1x\cos xdx=[x\sin x]_0^1-\int_0^1\sin xdx=\sin1-(1-\cos1).
$$

Alternatively, use the antiderivative $x\sin x+\cos x$ and evaluate its upper and lower values. At one the value is $\sin1+\cos1$; at zero it is one. Their difference is again $\sin1+\cos1-1$. The two methods agree because the definite formula is the product-rule identity integrated over the interval. This is more than a numerical check: it confirms the endpoint term and the sign of the remaining integral are consistent.

### A decision comparison for logarithms

For $\int\ln xdx$, there are two superficially plausible interpretations. One may write the integrand as $\ln x\cdot1$, or attempt to place $\ln x$ in $dv$. The second choice would require finding an antiderivative of $\ln x$ before the formula could be applied, which is the original unknown. It therefore fails as a method-selection step. The first choice gives $du=dx/x$ and $v=x$, resulting in $\int1dx$. This comparison does not establish that a choice is valid by category; it establishes that the new integral is strictly more elementary. The mnemonic's value is to prompt the first option, while the actual algebra confirms it.

A parallel comparison occurs with $xe^x$. The choice $u=x$, $dv=e^x dx$ removes the polynomial factor and leaves $\int e^x dx$. Reversing roles raises the polynomial degree in the remaining integral. Neither decomposition violates the theorem, but only one has a clear reduction. In proofs and worked solutions, explicitly naming the expected decrease helps the reader see why the selected terms are not arbitrary.


### Example 13: A linear power beside a scaled exponential

Evaluate $\int xe^{2x}dx$. Choose $u=x$ and $dv=e^{2x}dx$. Then $du=dx$ and $v=e^{2x}/2$. Hence

$$
\int xe^{2x}dx=\frac{xe^{2x}}2-\frac12\int e^{2x}dx
=\frac{xe^{2x}}2-\frac{e^{2x}}4+C.
$$

The factor from integrating the exponential appears twice: the first half is included in $v$, and the second half arises from integrating the remaining exponential. This is equivalent to $e^{2x}(2x-1)/4+C$. Differentiating the expanded form gives $e^{2x}/2+xe^{2x}-e^{2x}/2=xe^{2x}$. The check shows why combining constants too early can hide a missing factor.

### Example 14: A linear power beside sine

For $\int x\sin xdx$, put $u=x$ and $dv=\sin xdx$. Then $du=dx$ and $v=-\cos x$. Thus

$$
\int x\sin xdx=-x\cos x+\int\cos xdx=-x\cos x+\sin x+C.
$$

The sign of the first product is fixed by the antiderivative of sine. The sign of the remaining term is positive because the outer subtraction acts on $v\,du=-\cos xdx$. A direct derivative check gives $-\cos x+x\sin x+\cos x=x\sin x$. This example is useful for distinguishing the sign behavior from the cosine case: the same algebraic choice of $u$ does not imply the same trigonometric signs.

### Example 15: A scaled cosine factor

Evaluate $\int x\cos(3x)dx$. With $u=x$ and $dv=\cos(3x)dx$, we obtain $du=dx$ and $v=\sin(3x)/3$. Consequently,

$$
\int x\cos(3x)dx=\frac{x\sin(3x)}3-\frac13\int\sin(3x)dx
=\frac{x\sin(3x)}3+\frac{\cos(3x)}9+C.
$$

Both antiderivatives should be checked: differentiating $\sin(3x)/3$ gives $\cos(3x)$, and differentiating $-\cos(3x)/9$ gives $\sin(3x)/3$. These confirm the coefficients in the result. A derivative of the complete expression produces $x\cos(3x)$ plus two opposite sine terms, so the extra contributions cancel.

### Example 16: A linear power times a logarithm

Evaluate $\int x\ln xdx$ on $x>0$. Choose $u=\ln x$ and $dv=x dx$. Then $du=dx/x$ and $v=x^2/2$. Therefore

$$
\int x\ln xdx=\frac{x^2}{2}\ln x-\frac12\int xdx
=\frac{x^2}{2}\ln x-\frac{x^2}{4}+C.
$$

The choice lowers the logarithmic complexity to an ordinary power integral. Differentiating the product term yields $x\ln x+x/2$; differentiating the correction yields $-x/2$. This cancellation proves the result on its domain. The arbitrary constant is the only term that can vary without changing the derivative.

### Example 17: A logarithm integrated over positive endpoints

For $0<a<b$, evaluate $\int_a^b\ln xdx$ using the indefinite antiderivative or the definite formula. Using the latter, select $u=\ln x$ and $dv=dx$; then $du=dx/x$ and $v=x$. Therefore

$$
\int_a^b\ln xdx=[x\ln x]_a^b-\int_a^b1dx
=b\ln b-a\ln a-b+a.
$$

The condition $0<a<b$ ensures the logarithm is defined throughout the interval. The result is a number, not a family, and includes the lower endpoint with a minus sign. If instead one evaluates $x\ln x-x$ at both ends, the same expression follows. The equality verifies that the definite boundary formula is consistent with the antiderivative form.


### Example 18: A logarithmic cyclic integral

On $x>0$, consider $I=\int (\ln x)/x\,dx$. The differential factor $dx/x$ has antiderivative $\ln x$, so set $u=\ln x$ and $dv=dx/x$. Then $du=dx/x$ and $v=\ln x$. The integration-by-parts identity produces

$$
I=(\ln x)^2-I.
$$

Move the repeated integral to the left: $2I=(\ln x)^2$, hence

$$
\int\frac{\ln x}{x}dx=\frac12(\ln x)^2+C.
$$

The integral returns exactly, so solving an algebraic equation is appropriate. The factor one-half is required when the two copies are combined. This example also demonstrates that cyclic integration is not limited to sine and cosine. It is valid because the original integral appears with a nonzero coefficient after substitution. Differentiating the result gives $\ln x/x$ on its domain. For a definite interval $[1,e]$, evaluation gives $1/2$ because $\ln e=1$ and $\ln1=0$.

### Constants in intermediate cyclic equations

A notation point is important in a cyclic derivation. An indefinite integral represents a family, so writing $I=e^x\sin x-J$ suppresses constants that can be absorbed into the eventual arbitrary constant. The same applies to the equation for $J$. The algebraic solution determines one representative antiderivative, and the final $+C$ restores the full family. Adding a separate unrelated constant at every integration-by-parts line can make the equations appear to contain more free parameters than the original problem permits. They ultimately combine into one constant on the connected interval.

For a definite cyclic integral, the boundary terms are evaluated at the endpoints and no arbitrary constants occur. The cyclic unknowns are then numbers, and the two equations are ordinary scalar equations. The same algebraic procedure applies, but each parts step must preserve its own evaluated boundary contribution. This is another reason to use the definite formula directly when limits are present rather than carrying indefinite constants through the calculation.

### Why a formally valid choice may fail to help

Suppose a proposed split is mathematically allowed but its new integral is harder. The integration-by-parts identity remains true; the problem is strategic. For instance, reversing the usual choice in $\int xe^x dx$ differentiates the exponential and integrates $x$, producing an integral involving $x^2e^x$. This increases the polynomial degree. Repeating that choice would not create a terminating reduction. By contrast, differentiating the power lowers it. Thus the useful measure is not whether the formula can be written, but whether a controlled complexity decreases.

For a logarithmic integrand, the same test rejects treating $\ln x$ as $dv$ when its antiderivative is not already known. That choice presupposes a solution to the original integral. Choosing it as $u$ and pairing it with $dv=dx$ instead creates a simple remainder. In a rigorous solution, it is useful to state this reason briefly: the selected derivative removes the logarithm, while the selected antiderivative leaves an elementary product. This makes the choice auditable without claiming that LIATE is itself a proof.

When a degree or logarithm power decreases, count the remaining steps. For a polynomial of degree two multiplied by an exponential, the first differentiation leaves degree one and the second leaves degree zero. For a squared logarithm multiplied by one, the first differentiation leaves one logarithm, which is handled by the known logarithm formula. If the count does not decrease and no cyclic equation appears, pause and reevaluate the split. This simple progress check prevents an unproductive chain of valid but increasingly complicated identities.


### Example 19: A quadratic power and inverse tangent

For $\int x^2\tan^{-1}x dx$, select $u=\tan^{-1}x$ and $dv=x^2dx$. Then $du=dx/(1+x^2)$ and $v=x^3/3$. The parts identity gives

$$
\int x^2\tan^{-1}x dx=\frac{x^3}{3}\tan^{-1}x-\frac13\int\frac{x^3}{1+x^2}dx.
$$

Before integrating the remainder, use the exact decomposition $x^3/(1+x^2)=x-x/(1+x^2)$. Therefore its antiderivative is $x^2/2-\tfrac12\ln(1+x^2)$, and

$$
\int x^2\tan^{-1}x dx=\frac{x^3}{3}\tan^{-1}x-\frac{x^2}{6}+\frac16\ln(1+x^2)+C.
$$

This calculation shows that parts can produce an algebraic simplification step in addition to another direct integration. Differentiating the result gives the target: the extra rational terms cancel because $x^3+x=x(1+x^2)$. The domain is all real $x$.

### The role of connected intervals in the constant

The statement that antiderivatives differ by a constant is made on an interval. If the domain splits into disconnected pieces, a derivative condition on one piece does not determine the constant on another. For example, the real domain of $\ln|x|$ has two components, and a general antiderivative may use independent constants on $x<0$ and $x>0$. In the present logarithmic examples, the integrand $\ln x$ already restricts to the single interval $x>0$, so one $C$ is appropriate. For $\ln(x-1)$, the natural real interval is $x>1$. Stating the interval makes the constant convention mathematically precise without changing the elementary calculations.

In definite applications, the selected closed interval must remain inside a region where the functions and their derivatives are defined. A logarithmic interval must have positive arguments at every point. If an endpoint is a point where the integrand is undefined, the standard definite theorem does not apply directly at that endpoint. One should not use the boundary formula as though the endpoint values were finite; a separate limiting treatment would be required. This note uses ordinary finite intervals, so the clean hypothesis is that both endpoints and all interior points belong to the relevant domain.

### A verification identity for product answers

Many final expressions contain a product $P(x)Q(x)$ plus correction terms. To verify them systematically, differentiate the product first: $(PQ)'=P'Q+PQ'$. Then differentiate each correction term and collect like expressions. The unwanted term $P'Q$ or the extra contribution $PQ'$ should cancel against the derivative of the correction, leaving the original integrand. This procedure is particularly helpful for the polynomial-times-trigonometric examples because the same lower-degree products appear with opposite signs at neighboring steps.

For instance, the antiderivative of $x^2\cos x$ is $x^2\sin x+2x\cos x-2\sin x$. Differentiating term by term gives $2x\sin x+x^2\cos x+2\cos x-2x\sin x-2\cos x$. The cancellation is exact. If the final coefficient of $\sin x$ were not $-2$, the constant cosine terms would remain. Thus the derivative check can locate which coefficient in a repeated derivation is wrong, rather than merely indicating that the answer fails.


### Definite verification for a repeated trigonometric antiderivative

As a combined check, evaluate $\int_0^1x^2\sin xdx$. Repeated parts gives $F(x)=-x^2\cos x+2x\sin x+2\cos x$. Thus

$$
\int_0^1x^2\sin xdx=F(1)-F(0)=\cos1+2\sin1-2.
$$

The lower value is two because the last cosine term remains when $x=0$. The endpoint calculation should be performed only after the antiderivative is verified. Differentiating $F$ gives $-2x\cos x+x^2\sin x+2\sin x+2x\cos x-2\sin x=x^2\sin x$. The cancellations confirm the repeated formula; evaluating $F(0)$ confirms that the boundary term is not omitted. This example separates two independent checks: derivative correctness and endpoint correctness.

## 5. Mathematical Extensions, Limits, and Common Errors

The formula remains valid even when a choice is inefficient. This is why a failed attempt should be diagnosed rather than treated as a contradiction. For $\int xe^x dx$, choosing $u=e^x$ and $dv=x dx$ yields $x^2e^x/2-\tfrac12\int x^2e^x dx$. The new integral is more difficult than the original. The theorem still holds, but its strategic value is poor. LIATE suggests a better first choice, while comparison of the remainders confirms it.

A common sign error is to lose the minus before the remaining integral. Write the expression $uv-\int vdu$ explicitly before integrating the remainder. Then account separately for any sign already inside $v$ or $du$. In $\int x\sin xdx$, $v=-\cos x$ and the formula subtracts the product $vdu$; the two negatives give a positive cosine integral. Compressing these steps too early makes the sign difficult to audit.

Another frequent error is omitting a factor from a composite function. The antiderivative of $e^{2x}$ is $e^{2x}/2$, and the antiderivative of $\cos(3x)$ is $\sin(3x)/3$. Repeated application multiplies these factors across steps. A useful check is to differentiate each proposed $v$ immediately: if its derivative is not exactly the selected $dv/dx$, the parts calculation is already incorrect.

The mnemonic LIATE can be overused. It is not a theorem that forces a unique decomposition, and the functions in a product may not fit neatly into one category. It also cannot establish that the remaining integral is elementary. Use it to propose $u$, then compute $du$ and $v$ and inspect the remainder. For an implicit product such as $\ln x\cdot1$, the choice is made by purpose: differentiating the logarithm is helpful, while integrating the logarithm as $dv$ would demand the original task.

Repeated application needs a visible reason. A polynomial factor usually supplies one because its degree decreases with each differentiation. A power of a logarithm can supply another because its exponent drops. A cyclic exponential-trigonometric integral requires a different plan: label the original unknown and the companion integral, then solve the algebraic system. Applying parts indefinitely without monitoring the returned form is not a valid finishing strategy.

For indefinite integrals, include one final $+C$. Intermediate constants are absorbed into it. For definite integrals, use the boundary term $[uv]_a^b$ and do not add a free constant. Evaluate the complete upper expression minus the complete lower expression. If the integrand or a factor is undefined at an endpoint, first check whether the ordinary hypotheses hold; do not substitute a singular endpoint into a formula without justification.

The domain of a logarithm must be retained. The formula involving $\ln x$ applies for $x>0$, and $\ln(x-1)$ requires $x>1$. The inverse-tangent example has no real restriction on $x$, and $1+x^2$ is positive, so its logarithmic term is defined everywhere. Stating domains prevents the formula from being extended beyond the region where the original integrand exists.

Differentiation verifies an indefinite result more strongly than visual comparison. Apply the product rule to every product, apply the chain rule to every inner argument, and simplify only after listing the terms. The extra contributions should cancel and the original integrand should remain. For a definite problem, also verify the lower endpoint subtraction. A plausible-looking antiderivative can still have an incorrect sign, coefficient, or missing term, and these checks identify those errors.

The method is limited by the operations available. If $dv$ has no accessible antiderivative, the chosen split cannot proceed in elementary terms. If the new integral grows more complicated, another split or another method may be preferable. The identity itself does not promise a closed elementary answer. The appropriate conclusion is to reassess the method, not to force LIATE or repeat the same unproductive step.

A reliable final review asks four specific questions: does the selected $u$ simplify when differentiated; is $v$ an actual antiderivative of $dv$; was the remaining integral completed or deliberately solved as a cycle; and does differentiating the final expression recover the integrand on the stated domain? For definite work, add the endpoint check. These questions are tied directly to the mathematics and catch more errors than an unspecified instruction to be careful.






