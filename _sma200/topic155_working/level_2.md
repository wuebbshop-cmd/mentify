## 1. Foundational Concepts, Definitions, and Axioms

### Antiderivatives and indefinite integrals

Let $I$ be an interval and let $f:I\to\mathbb{R}$. A function $F$ differentiable on $I$ is an antiderivative, or primitive, of $f$ on $I$ when $F'(x)=f(x)$ for every $x\in I$. The indefinite integral denotes the family of such functions, not a single distinguished function. Its notation is



$$
\int f(x)\,dx=F(x)+C,
$$



where $C$ ranges over the real constants. The integrand is $f(x)$, and $dx$ records that the variable of integration is $x$. The integral sign and differential are read together. Changing the variable changes the derivative condition that defines the problem.

This interpretation expresses integration as the reverse of differentiation. If $F'=f$, then $F+C$ is also an antiderivative because the derivative of a constant is zero. On an interval, the converse is also exact: if $F'$ and $G'$ both equal $f$, then $(F-G)'=0$, so $F-G$ is constant. Thus every pair of antiderivatives differs by a constant on each connected interval of the domain. The $+C$ term describes precisely that freedom.

A useful verification principle follows directly from the definition: an asserted formula for an indefinite integral is valid wherever its expressions are defined if differentiating its right-hand side gives the integrand. This principle checks coefficients, signs, powers, and domains. It also distinguishes a formula from a merely plausible-looking expression.

### Domain and interval qualifications

Antiderivatives are considered on intervals on which the integrand is defined. The reciprocal $1/x$ is undefined at zero, so its antiderivatives are considered separately on intervals contained in $x>0$ or $x<0$. A logarithmic expression $\ln|x|$ works on either such interval, and for positive $x$ it reduces to $\ln x$. An antiderivative need not extend across a point at which the original integrand is undefined.

For $a^x$ as a real-valued exponential, the base must satisfy $a>0$. The formula dividing by $\ln a$ also requires $a\ne1$. The excluded case is not mysterious: when $a=1$, the integrand equals the constant function $1$, and its antiderivative is $x+C$. These qualifications prevent division by zero and make each statement mathematically meaningful.

### Scope of the basic formulas

The direct formulas concern powers $x^n$, the reciprocal, exponentials $a^x$ and $e^x$, and six trigonometric patterns: $\cos x$, $\sin x$, $\sec^2x$, $\sec x\tan x$, $\csc x\cot x$, and $\csc^2x$. Together these give ten standard formulas: two algebraic, two exponential, and six trigonometric. The trigonometric functions use their usual differentiation conventions.

The direct-formula method also uses linearity: sums and differences may be separated, and constant multiples may be extracted. It does not assert a product rule for integrals, nor does it allow a variable factor to be extracted as a constant. If elementary algebra changes a product or quotient into a sum of the listed forms, that algebra is performed before integration. The derivative check remains the final test of the result.

### Local families rather than a unique primitive

The word “family” has a precise consequence. If the domain is disconnected, such as a set split by a point where the integrand is undefined, the constant may be chosen independently on each connected interval. For $1/x$, one may use one constant on the positive half-line and another on the negative half-line. The compact notation $+C$ is understood locally on the interval being considered. It does not assert that a single differentiable primitive crosses a singularity.

For instance, on $(0,\infty)$ the functions $\ln x+4$ and $\ln x-11$ are both primitives of $1/x$. Their difference is the constant fifteen. On $(-\infty,0)$, $\ln|x|+K$ is also a primitive, but the constant $K$ is not forced to equal the constant used on the positive interval. This is simply the theorem that a function with zero derivative is constant on each interval, applied to the domain actually available.

The notation also separates the input function from its antiderivative. In $\int f(x)\,dx$, the integrand is $f(x)$; the final expression is a function whose derivative matches it. This distinction prevents a common conceptual confusion between “the function being integrated” and “the function obtained.” For example, when the integrand is $x^2$, the antiderivative is not its derivative $2x$; it is a function whose derivative equals $x^2$.

### Coefficients and variable dependence

The variable of integration determines which quantities are constant. If integrating with respect to $x$, a numerical coefficient such as $-3$ is constant, while $x$ is variable. A symbol such as $a$ may serve as a fixed base in $a^x$; its role is stated as a constant. This distinction underlies the constant-multiple theorem and the exponential formula.

A coefficient can be moved through the integral only if it is independent of the variable. This is not a typographical preference: it follows from the derivative identity $(kF)'=kF'$ for fixed $k$. When the factor depends on $x$, that identity changes and the simple extraction argument no longer applies. Preserving the distinction avoids claiming more than the theorem proves.

### Meaning of “indefinite”

An indefinite integral has no upper or lower endpoint and therefore does not produce a single numerical accumulation. It asks for antiderivatives. The constant $C$ is an essential part of this family notation. A condition such as a prescribed value of the antiderivative at one point could determine a particular constant, but absent such a condition, the complete result is the family. Every answer below is interpreted in this indefinite sense.

## 2. Theorems, Lemmas, and Analytical Properties

### Ten basic antiderivative formulas

For $n\in\mathbb{R}$ with $n\ne-1$,



$$
\int x^n\,dx=\frac{x^{n+1}}{n+1}+C.
$$



For $x\ne0$,



$$
\int \frac{1}{x}\,dx=\ln|x|+C,
$$



which is $\ln x+C$ on a positive interval. For a constant base $a>0$, $a\ne1$,



$$
\int a^x\,dx=\frac{a^x}{\ln a}+C,
$$



and



$$
\int e^x\,dx=e^x+C.
$$



The six trigonometric formulas are



$$
\begin{aligned}
\int \cos x\,dx&=\sin x+C,\\
\int \sin x\,dx&=-\cos x+C,\\
\int \sec^2x\,dx&=\tan x+C,\\
\int \sec x\tan x\,dx&=\sec x+C,\\
\int \csc x\cot x\,dx&=-\csc x+C,\\
\int \csc^2x\,dx&=-\cot x+C.
\end{aligned}
$$



The customary word “cosec” denotes the same function as $\csc$. Likewise, $\sec^2x$ means $(\sec x)^2$ and $\csc^2x$ means $(\csc x)^2$. The full integrand pattern, not an isolated function name, determines which formula is applicable.

### Derivation of the power and reciprocal formulas

For $n\ne-1$, differentiation gives



$$
\frac{d}{dx}\left(\frac{x^{n+1}}{n+1}\right)
=\frac{1}{n+1}(n+1)x^n=x^n.
$$



This proves that the displayed quotient is an antiderivative. The restriction is forced by the coefficient $n+1$ in the denominator. At $n=-1$, the power expression would require division by zero; the exceptional integrand is $x^{-1}=1/x$. On either interval excluding zero, $\frac{d}{dx}\ln|x|=1/x$, establishing the logarithmic formula. The power rule therefore covers all real exponents except exactly the one exponent handled by the reciprocal rule.

### Derivation of the exponential formulas

For $a>0$, $a\ne1$, the derivative identity is $\frac{d}{dx}a^x=a^x\ln a$. Consequently,



$$
\frac{d}{dx}\left(\frac{a^x}{\ln a}\right)
=\frac{a^x\ln a}{\ln a}=a^x.
$$



The nonzero denominator is valid precisely because $a\ne1$. With $a=e$, $\ln e=1$, producing $\int e^x\,dx=e^x+C$. If $a=1$, the integrand is $1$ rather than a nonconstant exponential, so the power formula with exponent zero gives $x+C$.

### Derivation of the trigonometric formulas

The derivative identities $\frac{d}{dx}\sin x=\cos x$ and $\frac{d}{dx}\cos x=-\sin x$ yield the first two rules, with the negative sign in the second required to recover positive $\sin x$. Since $\frac{d}{dx}\tan x=\sec^2x$, tangent is an antiderivative of secant squared. Since $\frac{d}{dx}\sec x=\sec x\tan x$, secant is an antiderivative of the secant-tangent product.

The remaining identities are $\frac{d}{dx}\csc x=-\csc x\cot x$ and $\frac{d}{dx}\cot x=-\csc^2x$. Negating the respective functions reverses these signs, so $-\csc x$ differentiates to $\csc x\cot x$, and $-\cot x$ differentiates to $\csc^2x$. Adding $C$ to any candidate changes none of these derivatives.

### Linearity statements

For functions $f,g$ with antiderivatives on a common interval and constants $\alpha,\beta$,



$$
\int\bigl(\alpha f(x)+\beta g(x)\bigr)\,dx
=\alpha\int f(x)\,dx+\beta\int g(x)\,dx,
$$



where a single arbitrary constant is understood on the right. The addition rule is obtained by setting both coefficients to one; the subtraction rule follows by taking one coefficient to be negative one. Repeated application gives term-by-term integration of any finite linear combination of basic integrands.

### Checking the hypotheses in examples

The power formula accommodates a range of exponents. With $n=0$, it returns $\int1\,dx=x+C$. With $n=1$, it returns $x^2/2+C$. With $n=-2$, it returns $-x^{-1}+C$. Each substitution follows the same algebra, but the domain changes when negative powers occur. The exceptional value remains exactly $n=-1$; no other negative exponent is excluded by the algebraic formula.

For the reciprocal, the absolute value is not decoration. On the negative interval, $\ln x$ is not real, while $\ln|x|$ is defined and differentiates to $1/x$. On a positive interval, the absolute value can be removed. The integral is never interpreted across zero because the integrand has a singularity there.

For the exponential rule, the derivative relation may be obtained by expressing $a^x$ as $e^{x\ln a}$ when $a>0$. Differentiation gives $e^{x\ln a}\ln a=a^x\ln a$. Thus dividing by $\ln a$ is exactly the coefficient correction needed. When $a=e$, the correction is one. When $a=1$, this representation has $\ln a=0$ and the derivative is simply that of a constant function; direct integration as $x+C$ is the correct treatment.

### Trigonometric sign table in words

The six trigonometric pairs can be organized by asking for the derivative of the proposed answer. Sine differentiates to cosine, so cosine integrates to sine. Cosine differentiates to negative sine, so sine integrates to negative cosine. Tangent differentiates to secant squared, so secant squared integrates to tangent. Secant differentiates to secant times tangent, so that product integrates to secant. Cosecant differentiates to negative cosecant times cotangent, so that product integrates to negative cosecant. Cotangent differentiates to negative cosecant squared, so cosecant squared integrates to negative cotangent.

This verbal table preserves the direction of each pair. The sign is determined by the derivative of the candidate antiderivative, not by whether the integrand itself appears positive or negative. If a coefficient is present, multiply it after choosing the correct signed pair. For example, a negative coefficient multiplying sine combines with the formula's negative sign and results in a positive cosine coefficient.

### Why these are complete matches, not partial cues

A power integrand is a power of the variable with a fixed exponent; an exponential integrand has the variable in the exponent and a fixed positive base. The reciprocal is singled out because it is the one power that does not use the power formula. The trigonometric patterns include specific products and squares. A term must match the complete pattern before applying the corresponding formula.

This distinction can be made algebraically. $\sec x\tan x$ is a product but is explicitly listed as one complete integrand. That does not grant a general product rule. Similarly, $\csc^2x$ is a square pattern, whereas $\csc x$ alone is not the same expression. Recognition depends on the exact arrangement of factors, not on visual similarity.

### A derivation check for every family

For powers, differentiate the quotient and observe cancellation of the new exponent. For the reciprocal, use the logarithmic derivative on a domain excluding zero. For exponentials, the derivative introduces $\ln a$, which is cancelled by division. For trigonometric expressions, use the six standard derivative identities individually. For sums, apply derivative linearity; for constants, use that a constant multiple commutes with differentiation.

Thus each rule has a short reason that can be reconstructed rather than memorized as an isolated fact. The reconstructed argument also serves as a diagnostic: if a proposed formula does not differentiate correctly, it cannot be saved by attaching $C$.

## 3. Formal Proofs, Derivations, and Methods

### Proof of linearity by differentiation

Choose antiderivatives $F'=f$ and $G'=g$ on a common interval. For constants $\alpha$ and $\beta$, the derivative of $\alpha F+\beta G$ is



$$
(\alpha F+\beta G)'=\alpha F'+\beta G'=\alpha f+\beta g.
$$



Thus $\alpha F+\beta G$ is an antiderivative of $\alpha f+\beta g$. Since any two antiderivatives on the interval differ by a constant, the full integral is represented by $\alpha F+\beta G+C$. This proves both the constant-multiple property and the sum/difference property without requiring a separate integration law for every possible combination.

A subtle point is that the constants appearing in separate primitive expressions can be consolidated. If one writes $\alpha(F+C_1)+\beta(G+C_2)$, its constant contribution is $\alpha C_1+\beta C_2$, which ranges over constants. Writing one $C$ therefore describes exactly the same family and is the standard final form.

### The power rule, including negative and fractional exponents

The power proof uses the differentiation rule for real powers on intervals where the expression is defined. For positive $x$, any real exponent is permitted; for negative integer powers, the domain excludes zero; and for other real powers, the real domain must be respected. The algebra of the proof remains the same: differentiating $x^{n+1}/(n+1)$ multiplies by $n+1$ and lowers the exponent by one. The restriction $n\ne-1$ makes cancellation valid.

Examples illustrate the denominator carefully. For $n=6$, the answer is $x^7/7+C$. For $n=-4$, the new exponent is $-3$ and the denominator is $-3$, giving $-x^{-3}/3+C$. For $n=1/2$, the new exponent is $3/2$ and the divisor is $3/2$, giving $2x^{3/2}/3+C$. Differentiation of each expression returns the original power. At $n=-1$, the algebraic proof has no admissible denominator and the logarithmic derivative supplies the separate result.

### Algebraic preparation is logically prior

Linearity applies to a sum, so an expression written as a product or quotient may first require elementary algebra. For example, expanding $(x+2)(x-5)$ produces $x^2-3x-10$, a sum of powers and a constant. The integral can then be computed term by term. Similarly,



$$
\frac{2x^3+3x^2-4x+8}{x}=2x^2+3x-4+\frac{8}{x},
$$



for $x\ne0$. Each resulting term has a listed antiderivative. A factorization such as $(x+1)(x+4)/(x+1)$ reduces to $x+4$ wherever the original denominator is nonzero. The original domain remains relevant even after cancellation.

No algebraic rewrite should silently alter an expression's domain or signs. A useful discipline is to write the simplified integrand on a separate line, then integrate that line. This separates algebra verification from antiderivative verification and makes a later differentiation check easier to interpret.

### Procedure for a finite sum

Given a finite combination, first identify the variable and transcribe the integrand accurately. Group terms by the outer addition and subtraction signs. Rewrite reciprocal powers if doing so clarifies the exponent, but test for exponent negative one. Move numerical constants outside their integrals. Match each remaining term to one of the ten formulas, simplify coefficients, and combine the antiderivatives. Append one arbitrary constant.

The order of sign handling can be formalized by treating every term as a coefficient times a basic function. For example, the coefficient of a sine term may already be negative; the antiderivative rule supplies another negative sign. Multiplying the two signs only after recording both avoids losing the sign. Likewise, a negative coefficient in front of $x^{-2}$ combines with the negative new exponent in the power-rule denominator.

### Verification theorem and error localization

If $H$ is the proposed result, compute $H'$ term by term and compare it with the original integrand on its domain. Equality proves that $H$ is an antiderivative; the family $H+C$ then gives all antiderivatives on each interval. When the equality fails, locate the first mismatching term. A coefficient discrepancy usually indicates a missing divisor or an incorrectly extracted constant. An exponent discrepancy indicates an incorrect power adjustment. A sign discrepancy often comes from the sine, cosecant, or cotangent derivative identity, or from the original subtraction sign.

The check also validates the arbitrary constant: differentiating it yields zero, so it leaves the required derivative unchanged. Conversely, omitting it leaves only one candidate rather than the complete family. The constant is a structural part of the indefinite-integral statement.

### Limits of the linearity method

Linearity is not multiplicativity. From the derivative rules one cannot infer that the integral of $f(x)g(x)$ equals the product of separate antiderivatives, nor that an $x$-dependent factor can be moved outside the integral. The rule only separates sums and extracts constants. If a product can be expanded into a finite sum of powers, expansion makes it manageable; if it cannot be put into the listed forms by the permitted elementary algebra, the present direct method does not apply. This explicit boundary prevents overgeneralizing the theorem.

### Finite linear combinations

The two linearity rules extend by induction to any finite sum. For terms $c_j f_j(x)$, where each $c_j$ is constant and each $f_j$ has a primitive $F_j$, the derivative of $\sum_{j=1}^{m}c_jF_j(x)$ is $\sum_{j=1}^{m}c_jf_j(x)$. Therefore



$$
\int\left(\sum_{j=1}^{m}c_jf_j(x)\right)dx
=\sum_{j=1}^{m}c_jF_j(x)+C.
$$



The finite-sum statement is just repeated use of the two-term theorem. It does not require each term to belong to the same family; a polynomial term, an exponential, and a trigonometric term can be integrated separately provided each matches a valid formula on a common domain.

For example, an integrand such as $2x^3-5\cos x+3e^x$ is a linear combination of three basic forms. The primitive is $x^4/2-5\sin x+3e^x+C$. Differentiation returns $2x^3-5\cos x+3e^x$. The constants are treated uniformly, and no interaction term appears because differentiation is linear.

### Why there is no product law

The proof of linearity uses the identity $(F+G)'=F'+G'$ and the constant multiple identity $(kF)'=kF'$. It does not use a product identity. In fact, differentiation of a product gives $F'G+FG'$, not simply a product of derivatives. Therefore reversing differentiation cannot justify multiplying antiderivatives term by term. The absence of a general product rule is a mathematical limitation, not an omitted convenience.

If a product is a product of polynomials, ordinary expansion may rewrite it as a sum of powers, after which the finite linear-combination theorem applies. If it is not reducible to the listed forms by the elementary algebra permitted here, these direct properties do not resolve it. The distinction between algebraic rewriting and an integration theorem should remain explicit.

### Algebraic simplifications with domain control

Suppose a rational expression has numerator and denominator with a common factor. Cancellation produces an equal function only on the part of the domain where the original denominator is nonzero. An antiderivative obtained after cancellation is valid on each interval of that domain. For a quotient over $x$, division term by term may produce a reciprocal, and that term then uses the logarithm rule. The denominator should not be silently discarded.

A useful two-stage verification is: first multiply or divide back to ensure the simplified expression equals the original wherever defined; then differentiate the proposed primitive to recover the simplified expression. This proves equality with the original integrand on the proper domain. It also makes clear which error would arise if a final derivative looked correct but the algebraic simplification had been wrong.

### Constants in an antiderivative family

When each term is integrated separately, one may write a constant for every term, but this representation is redundant. If $F_1+C_1$ and $F_2+C_2$ are combined with coefficients, all constant contributions form a single scalar. Conversely, any desired scalar can be represented by that combined constant. Hence the family has exactly one free additive parameter on a connected interval, as established by the difference-of-primitives argument.

This also explains why constants are not multiplied into a special “integration constant correction.” For instance, $k(F+C_1)=kF+kC_1$ and $kC_1$ still ranges over all constants when $k$ is fixed and nonzero. If $k=0$, the integral of the zero function is simply $C$. The final notation remains one arbitrary constant in either case.

### Why normalization should precede linearity

Suppose an integrand is presented as $\frac{3x^2+6x}{3}$. Simplifying first gives $x^2+2x$, after which linearity applies term by term. Alternatively, extracting the constant factor $1/3$ from the entire numerator integral and then splitting gives the same answer. The two routes agree because constant multiplication and addition are both linear operations. A carefully written solution should choose the clearer route and apply each operation consistently.

For a quotient by $x$, dividing the numerator termwise is often more informative than treating $1/x$ as a factor outside. The term $x/x$ becomes 1, while a constant over $x$ remains reciprocal. The distinction determines whether the antiderivative is a linear term or a logarithm. This is a useful check on any simplification involving powers of the variable.

### Why the general trigonometric formulas do not merge

The formula for $\sec^2x$ is justified by the derivative of tangent; the formula for $\sec x\tan x$ is justified by the derivative of secant. They are separate identities, even though both involve secant. Similarly, $\csc x\cot x$ is the negative derivative of cosecant, whereas $\csc^2x$ is the negative derivative of cotangent. The right-hand antiderivatives differ, and differentiating the wrong one exposes the mismatch.

When a mixed trigonometric sum includes all these patterns, linearity permits each one to be treated separately. It does not create an identity for an unlisted single factor. This is the exact extent of the theorem and provides a rigorous stopping rule for formula selection.

### Uniqueness up to a constant

If $F'=f$ and $G'=f$ on the same interval, then $(F-G)'=0$. A differentiable function with zero derivative on an interval is constant there, so $F-G=C$ and $G=F-C$. This proves that the notation $F+C$ describes not merely some antiderivatives, but every antiderivative on that interval. It is the precise mathematical reason the constant completes the answer.

For a domain with separate intervals, apply the same argument on each interval. The constants need not agree across a point where the integrand is undefined. This distinction is relevant to reciprocal and trigonometric expressions and is consistent with the local domain qualifications stated with their formulas.

## 4. Representative Worked Examples and Solutions

### Example 1: A polynomial with a fractional power

Evaluate $\int(5x^{3/2}-4x^{1/3}+7)\,dx$. Linearity gives three terms. For the first, $n=3/2$, so the new exponent is $5/2$ and division by $5/2$ multiplies the coefficient by $2/5$. The result is $2x^{5/2}$. For the second, $n=1/3$, so the new exponent is $4/3$ and division by $4/3$ gives $-3x^{4/3}$. The constant integrates to $7x$. Therefore the answer is $2x^{5/2}-3x^{4/3}+7x+C$.

Differentiate: the first term yields $5x^{3/2}$, the second yields $-4x^{1/3}$, and the third yields $7$. This confirms both exponent and coefficient calculations. The example is naturally interpreted on a domain where the fractional powers are real.

### Example 2: A sum containing two negative powers and a reciprocal

Find $\int(6x^{-5}+3x^{-1}-2x^{-2})\,dx$. The middle exponent is the exceptional value $-1$, while the other two are handled by the power formula. The first term gives $6x^{-4}/(-4)=-\frac32x^{-4}$. The middle term gives $3\ln|x|$. The last term gives $-2x^{-1}/(-1)=2x^{-1}$. Thus



$$
\int(6x^{-5}+3x^{-1}-2x^{-2})\,dx=-\frac{3}{2}x^{-4}+3\ln|x|+2x^{-1}+C,
$$



on any interval not containing zero. Differentiating $2x^{-1}$ gives $-2x^{-2}$, confirming the last sign.

### Example 3: Simplifying a rational expression

Evaluate



$$
\int\frac{x^2+7x+12}{x+3}\,dx.
$$



Factor the numerator: $x^2+7x+12=(x+3)(x+4)$. On the domain $x\ne-3$, the quotient simplifies to $x+4$. The integral is therefore $x^2/2+4x+C$. The original integrand is undefined at $x=-3$, so the antiderivative statement applies separately on intervals that avoid that point. Differentiation returns $x+4$, equal to the original quotient wherever it is defined.

### Example 4: Exponential coefficients and a constant base edge case

Integrate $3\cdot 2^x-\frac12 5^x+1$. The first two terms use the base-specific formula, while the final constant uses the $n=0$ power rule. The result is



$$
\frac{3\cdot2^x}{\ln2}-\frac{5^x}{2\ln5}+x+C.
$$



Differentiating cancels each logarithmic denominator and returns $3\cdot2^x-\frac12 5^x+1$. If an expression were written as $1^x$, it should first be recognized as $1$ and integrated as $x$, not processed by dividing by $\ln1$.

### Example 5: Trigonometric terms chosen to test all signs

Evaluate $\int(4\sin x-3\cos x+2\csc x\cot x-5\csc^2x)\,dx$. Apply each formula with its coefficient intact. The four antiderivative terms are $-4\cos x$, $-3\sin x$, $-2\csc x$, and $5\cot x$, respectively. The last two signs deserve attention: both basic formulas have a negative sign, so the coefficient $-5$ on cosecant squared yields a positive $5\cot x$. The combined answer is



$$
-4\cos x-3\sin x-2\csc x+5\cot x+C.
$$



Differentiation gives $4\sin x-3\cos x+2\csc x\cot x-5\csc^2x$. This single check confirms all four sign choices.

### Example 6: Expansion followed by termwise integration

Compute $\int(3x-2)(x^2+x+1)\,dx$. Expand first: $(3x-2)(x^2+x+1)=3x^3+x^2+x-2$. Integrate each term: $3x^3$ gives $3x^4/4$; $x^2$ gives $x^3/3$; $x$ gives $x^2/2$; and $-2$ gives $-2x$. Hence the result is



$$
\frac34x^4+\frac13x^3+\frac12x^2-2x+C.
$$



Differentiation recovers the expanded polynomial, and multiplication of the original factors confirms that this is the same integrand. The two checks separate the algebra and calculus steps.

### Example 7: Division that creates a logarithmic term

Evaluate $\int\frac{4x^3-2x^2+6x-9}{x}\,dx$. Divide each numerator term by $x$ to get $4x^2-2x+6-9/x$. Integrating gives



$$
\frac43x^3-x^2+6x-9\ln|x|+C.
$$



The derivative of the logarithmic term is $-9/x$, while the other derivatives return the polynomial terms. The domain excludes zero, as did the original quotient.

### Example 8: A mixed expression and complete verification

Find an antiderivative of $7x^5+2\cdot 4^x-3\sec x\tan x+6\csc^2x$. Separate the four terms. The power term gives $7x^6/6$. The exponential gives $2\cdot4^x/\ln4$. The secant-tangent term gives $-3\sec x$. The cosecant-squared term gives $-6\cot x$. Therefore



$$
\frac76x^6+\frac{2\cdot4^x}{\ln4}-3\sec x-6\cot x+C
$$



is an antiderivative. Its derivative is $7x^5+2\cdot4^x-3\sec x\tan x+6\csc^2x$, since the negative coefficient on cotangent combines with $\frac{d}{dx}\cot x=-\csc^2x$. This confirms the complete result.

### Example 9: Distinguishing the exceptional exponent

Evaluate $\int(8x^{-1/2}-5x^{-1}+2x^{-3/2})\,dx$. The middle exponent is the exceptional value; the first and third use the power rule. For $8x^{-1/2}$, raise the exponent to $1/2$ and divide by $1/2$, producing $16x^{1/2}$. For $-5x^{-1}$, use the logarithmic formula to obtain $-5\ln|x|$. For $2x^{-3/2}$, the new exponent is $-1/2$ and the divisor is $-1/2$, giving $-4x^{-1/2}$. Thus



$$
16x^{1/2}-5\ln|x|-4x^{-1/2}+C
$$



is the result on an interval where the integrand is real and defined. Differentiating each term gives $8x^{-1/2}$, $-5x^{-1}$, and $2x^{-3/2}$ respectively. The comparison shows why the exceptional exponent must be identified term by term rather than treating all negative powers alike.

### Example 10: Combining a product expansion with an exponential

Find an antiderivative of $(x-2)(x+3)+4\cdot 3^x$. Expand the product to obtain $x^2+x-6$. The power terms integrate to $x^3/3+x^2/2-6x$. The exponential contributes $4\cdot3^x/\ln3$. Therefore



$$
\frac{x^3}{3}+\frac{x^2}{2}-6x+\frac{4\cdot3^x}{\ln3}+C
$$



is a primitive. Differentiating the polynomial terms returns the expansion, while the logarithmic denominator cancels in the exponential derivative. Multiplying $(x-2)(x+3)$ again confirms the original integrand.

### Example 11: Several trigonometric matches and coefficient signs

Evaluate $\int(-2\sin x+3\sec^2x-4\sec x\tan x+\csc x\cot x)\,dx$. The first term integrates to $2\cos x$ because both its coefficient and the sine formula are negative. The second gives $3\tan x$. The third gives $-4\sec x$. The fourth gives $-\csc x$. Hence



$$
2\cos x+3\tan x-4\sec x-\csc x+C.
$$



Differentiate: $2\cos x$ gives $-2\sin x$; $3\tan x$ gives $3\sec^2x$; $-4\sec x$ gives $-4\sec x\tan x$; and $-\csc x$ gives $\csc x\cot x$. All four terms match, demonstrating that coefficient signs and formula signs must be combined rather than memorized separately.

### Example 12: Solving a zero-antiderivative condition

Suppose an instruction asks for the values of $x$ satisfying $\int(2x-9)\,dx=0$. First find the indefinite integral: $x^2-9x+C$. If the intended exercise uses the basic antiderivative with the constant omitted while asking for its zeros, set the displayed primitive $x^2-9x$ equal to zero and factor it as $x(x-9)=0$, giving $x=0$ or $x=9$. If the arbitrary integration constant is retained as a general family, the equation is $x^2-9x+C=0$, whose solutions depend on the chosen $C$.

The distinction is essential: an equation involving an indefinite integral is not fully determined until the constant convention or an additional condition is specified. In a routine exercise that asks for zeros of the integrated expression, the expected calculation is usually to use the primitive without an added free constant for that subquestion. State the interpretation rather than silently pretending the arbitrary constant has a fixed value.

### Example 13: Repeated powers and one final constant

Compute $\int(3x^2+2x+1+\cos x)\,dx$. The polynomial terms give $x^3+x^2+x$, and cosine gives $\sin x$. The final expression is $x^3+x^2+x+\sin x+C$. If the terms were integrated separately with constants $C_1,C_2,C_3,C_4$, their sum would collapse to one arbitrary constant. Differentiating the compact expression returns the original integrand exactly.

### Example 14: A quotient that becomes a reciprocal plus powers

Integrate $\frac{5x^3-3x^2+4x+2}{x}$. Division gives $5x^2-3x+4+2/x$. The primitive is



$$
\frac53x^3-\frac32x^2+4x+2\ln|x|+C.
$$



The algebraic division is part of the solution: multiplying each simplified term by $x$ reconstructs the original numerator. The derivative of the logarithm gives the reciprocal term, while the other derivatives return the polynomial. The domain excludes zero.

### Example 15: A rational expression reduced by factoring

Evaluate $\int\frac{x^2+6x+8}{x+2}\,dx$. Factor the numerator as $(x+2)(x+4)$. On $x\ne-2$, the quotient equals $x+4$, so the antiderivative is $x^2/2+4x+C$. Differentiation returns the simplified quotient, and the original denominator identifies the excluded point. This example tests factorization and domain retention, rather than a new integration formula.

### Example 16: Coefficient aggregation after linearity

Compute $\int(2x^3-5x^3+7x^3)\,dx$. One may combine coefficients first to obtain $4x^3$, giving $x^4+C$. Alternatively, integrate each term and combine: $x^4/2-5x^4/4+7x^4/4+C=x^4+C$. Both routes agree because the integral is linear. Combining first is shorter; splitting first makes the constant-multiple property explicit. A derivative check returns $4x^3$.

## 5. Mathematical Extensions, Limits, and Common Errors

### Domain-sensitive statements

The formula $\int x^n\,dx=x^{n+1}/(n+1)+C$ is stated for $n\ne-1$, on a domain where the relevant real power is defined. Negative integer powers exclude zero. Fractional powers may require a restricted real domain, depending on the denominator of the exponent. The reciprocal formula is valid separately on intervals contained in either side of zero. Writing $\ln|x|$ captures both sides; writing $\ln x$ presumes $x>0$.

For exponentials, the hypotheses $a>0$ and $a\ne1$ are logically distinct. Positivity gives a real exponential base, while excluding one keeps $\ln a$ nonzero. At $a=1$, the integrand is constant and the power formula applies. A complete answer should not conceal an excluded value by dividing by zero.

Trigonometric functions also have domains. Tangent and secant are undefined where cosine vanishes; cotangent and cosecant are undefined where sine vanishes. The antiderivative identities hold on intervals that avoid those singular points. As with the reciprocal, a single constant is understood on each interval of definition.

### Specific error patterns and their diagnosis

**Wrong new exponent.** If the integrand contains $x^4$, the proposed antiderivative must contain a fifth power, not a fourth or sixth. Differentiate the candidate and compare exponents.

**Wrong divisor.** The denominator is the new exponent $n+1$. For $x^4$, divide by five. If the answer is $x^5/4$, its derivative is $5x^4/4$, revealing the error.

**Power rule at the excluded exponent.** Substituting $n=-1$ gives a zero denominator. The correct result is logarithmic, with absolute value when both positive and negative intervals are considered.

**Incorrect exponential divisor.** Dividing by $a$ does not cancel the factor from differentiating $a^x$. The derivative contributes $\ln a$, so the divisor must be $\ln a$.

**Trigonometric sign reversal.** The derivative of cosine is negative sine, while the derivative of cotangent is negative cosecant squared. Hence the respective antiderivatives of sine and cosecant squared carry negative signs. For cosecant times cotangent, the antiderivative is negative cosecant. Checking derivatives isolates these signs immediately.

**Incorrect linearity.** The integral of a sum separates into a sum, and a constant factor may be extracted. The integral of a product does not generally separate into a product of integrals. Nor may an $x$-dependent factor be treated as constant.

**Multiple constants obscuring the family.** Separate calculations may produce $C_1,C_2,$ and so on, but their combined contribution is an arbitrary constant. A single $C$ is both complete and clearer.

**Algebra mistaken for integration.** Cancelling a common factor or dividing a polynomial by $x$ changes the visible form, but every transformed expression must remain algebraically equivalent on the original domain. A derivative check alone tests the simplified integrand; a separate algebra check confirms the simplification.

### Distinguishing a direct match from an unsupported pattern

A direct match requires the entire integrand term to be one of the listed forms, possibly multiplied by a constant. For example, $\sec^2x$ matches a direct formula; $\sec x$ alone does not match that formula. Likewise, $\csc^2x$ and $\csc x\cot x$ are different patterns with different antiderivatives. A sum of matched terms is handled by linearity, but a product of unmatched terms is not made valid by splitting it artificially.

If simple expansion or division produces only powers, reciprocal, exponential, or listed trigonometric forms, continue with the direct rules. If not, the expression lies beyond this formula set. Recognizing that boundary is more rigorous than forcing a memorized identity onto a nonmatching integrand.

### A verification protocol

For a proposed answer $H(x)+C$, differentiate $H$ on the domain of the original integrand. Compare term by term. The power terms must restore the original exponents and coefficients. A logarithmic term must return a reciprocal. Each exponential term must reproduce its base power after its logarithmic factor cancels. Trigonometric derivatives must restore the exact product or square and the original sign.

Then compare the simplified expression with the original one, especially if expansion, factorization, cancellation, or division was used. Finally confirm the domain and the arbitrary constant. These checks cover separate failure points: algebra, formula selection, arithmetic, signs, and completeness. They are short enough to apply even to a multi-term integral.

### Summary of the mathematical structure

The direct formulas are verified by differentiation, and the two linearity rules are proved by the derivative's linearity. The constant term reflects the fact that differentiation annihilates constants. The exceptional power $x^{-1}$ is governed by the logarithmic derivative, while the exponential base contributes its factor $\ln a$. Each trigonometric pair is a reversal of a standard derivative identity. Together these facts form a coherent system: every accepted antiderivative can be checked in the forward direction, and the restrictions explain exactly where each formula applies.

### Error correction as a mathematical test

Consider the claim $\int x^3\,dx=x^4/3+C$. Differentiating the right-hand side gives $4x^3/3$, not $x^3$. The error is exposed because the new exponent, four, is not the divisor. Replacing the result with $x^4/4+C$ fixes the coefficient. For a negative power, the same test is even more valuable: integrating $x^{-3}$ yields $x^{-2}/(-2)+C$, whose derivative is $x^{-3}$.

For an exponential claim, differentiating $a^x/a$ gives $a^x\ln(a)/a$, which generally differs from $a^x$. Differentiating $a^x/\ln a$ cancels the exact factor introduced by differentiation. This comparison identifies the reason for the denominator rather than treating it as a memorized token.

For trigonometric signs, test the proposed antiderivative itself. A claim that $\int\sin x\,dx=\cos x+C$ differentiates to $-\sin x$, so the sign is wrong. The corrected candidate $-\cos x+C$ differentiates to $\sin x$. The same method checks $-\cot x$ for cosecant squared and $-\csc x$ for cosecant times cotangent.

### Distinguishing three kinds of constants

A numerical coefficient such as 5 is fixed and can be extracted from an integral. The variable $x$ changes and cannot be extracted. The arbitrary integration constant $C$ is introduced after finding an antiderivative and records all vertical shifts. These roles should not be conflated. The coefficient is part of the integrand; the arbitrary constant is part of the family of answers.

When a coefficient multiplies an entire antiderivative, it may also scale the constant temporarily, but the scaled constant is still arbitrary. Thus the conventional one-$C$ final answer is complete. If an initial-value condition is added, then the constant can be determined by substitution; without such a condition, it must remain arbitrary.

### Formula boundaries and responsible notation

The direct trigonometric list is specific. A square and a product are not interchangeable, and an unpowered secant does not match the secant-squared formula. The same applies to cosecant. A reader should identify the exact pattern before integrating. If a problem uses a function outside the list and ordinary algebra does not reduce it, no direct formula has been established here.

Use consistent notation: $\csc x$ and “cosec $x$” are equivalent; $\ln|x|$ is suitable on nonzero real intervals; $\ln x$ is appropriate when positive $x$ is assumed; and the exponent in $a^x$ belongs to the variable. Writing every formula in a way that displays its condition prevents a correct computational pattern from being applied outside its domain.

### Final audit sequence

A rigorous final audit can be completed in five checks. First, compare the simplified integrand with the original expression and note any excluded denominator values. Second, verify each formula match, especially the exponent negative one and the base one cases. Third, differentiate every term and compare coefficients, powers, and signs. Fourth, verify that one arbitrary constant is present. Fifth, state the interval or domain qualification when the integrand is singular or a real power requires it.

This sequence is not an unrelated checklist: each item corresponds to a distinct mathematical condition. Algebraic equivalence establishes the integrand being solved; formula hypotheses establish validity; differentiation establishes the primitive; the constant establishes completeness; and the domain establishes where the equality holds. Together they turn a short computation into a complete indefinite-integral statement.

### Why interval language is part of the answer

The derivative equality is asserted only where both sides are defined. For a reciprocal term, zero is excluded; for tangent or secant terms, cosine zeros are excluded; for cotangent or cosecant terms, sine zeros are excluded. The primitive formula applies on each interval between singular points. The constant may differ between such intervals because there is no derivative information connecting values across a point outside the domain.

This qualification is especially relevant after cancelling a factor. If an original quotient is undefined at a value but its simplified form is not, the primitive remains an antiderivative of the original expression only on the original domain. A concise note such as “for x not equal to the cancelled denominator root” preserves this restriction without obscuring the calculation.

### From derivative identities to the formula set

Each trigonometric integral is selected by reversing a derivative identity, not by using a single generic trigonometric principle. The pairs are asymmetric in sign: cosine and sine reverse with one negative sign; tangent and secant produce positive derivatives in their listed forms; cosecant and cotangent introduce negative derivatives. Writing the exact derivative beside the candidate is often the shortest rigorous justification.

Likewise, the exponential formula depends on the derivative of the base power. The factor $\ln a$ is tied to the fixed base, not to an arbitrary coefficient in front of the integrand. A coefficient $k$ multiplying $a^x$ remains as $k$ in front of the final result. This distinction prevents accidentally replacing $k$ with a divisor or cancelling it against $\ln a$.

### A final consistency test

An answer that passes only an arithmetic check may still omit a constant or ignore the domain. An answer with $+C$ may still have the wrong coefficient. Complete verification therefore compares the derivative with the integrand, checks the transformation that produced the integrand, and confirms the stated domain. These are independent conditions, each catching a different class of error.