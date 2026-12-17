## 1. Foundational Concepts, Definitions, and Axioms

### What a marker is looking for

A basic indefinite-integral question tests three linked skills: recognition of the integrand, accurate application of a reverse-derivative formula, and completeness of the family of answers. Multi-term questions add linearity and algebraic preparation. A strong response makes those steps visible enough to earn method credit, but avoids writing a separate derivation for every memorized formula unless proof is requested.

The first decision is not “Which formula do I remember?” but “What is the exact integrand after permissible simplification?” Mark each term, its coefficient, and any sign. Then identify the variable from the differential. A term with a power of the variable, a reciprocal, an exponential base, or a listed trigonometric pattern has a direct match. If a fraction or product hides those patterns, perform the necessary algebra first and keep the original domain in mind.

### Five-stage exam routine

1. **Transcribe and classify.** Copy the full integrand accurately. Separate terms only at external addition and subtraction signs. A minus sign belongs to the term that follows it.
2. **Prepare the algebra.** Expand polynomial products, divide each numerator term by a simple denominator, or cancel a common factor where allowed. Do not invent a general product rule.
3. **Choose the exact rule.** For a power, check that the exponent is not negative one. For a reciprocal, use the logarithm. For $a^x$, keep $\ln a$ in the denominator and check the base. For trigonometric terms, match the full expression and sign.
4. **Integrate and simplify.** Extract only fixed numerical factors, integrate term by term, simplify coefficients, and use one final constant.
5. **Audit by differentiation.** Verify that every original term returns with its coefficient and sign. Confirm the constant and any domain restriction.

This order makes the working easy to mark. It separates algebra marks from formula marks and gives a clear line of reasoning if one arithmetic slip occurs.

### Where method marks tend to sit

In a multi-term problem, credit can be earned for splitting correctly, applying the right formula to each term, simplifying coefficients, preserving signs, and including the arbitrary constant. A correct final expression with no visible intermediate steps may fail to show whether the result came from valid linearity or a lucky guess. Conversely, excessive prose can obscure a simple calculation. One clean line per major decision is usually enough.

For a direct-formula recall item, state the condition beside the formula when it matters. Writing the power rule without $n\ne-1$ invites confusion at the reciprocal. Writing the exponential rule without $a>0$ and $a\ne1$ hides the denominator condition. If asked to justify a rule, differentiate the proposed right-hand side and show that the original integrand is recovered.

### The constant as an assessed idea

The constant is frequently marked separately because it tests understanding of what an indefinite integral represents. The derivative of a constant is zero, so the integrand cannot identify the original vertical shift. Place one $+C$ at the end of the complete result. If a problem separately asks for zeros of an integrated expression, read its intended convention carefully: a free $C$ would make the roots depend on $C$, while an exercise that asks for a particular displayed primitive may be treating the constant as omitted for that follow-up.

### Recognizing the boundary of the task

A direct question may include several families at once, but each term should still match a listed pattern after algebra. A quotient that simplifies to a polynomial plus a reciprocal is within reach; a polynomial product can be expanded. A product such as $x\cos x$ cannot be split by linearity, and a lone secant does not match the secant-squared formula. Recognizing a nonmatch is an important exam skill: do not claim a rule that has not been established.

### Handling the three common question formats

A formula-recall prompt rewards exact conditions and signs. Write the general power result together with its exception; separate the reciprocal; distinguish a general exponential base from the special base $e$; then list each trigonometric pattern with its matching primitive. A response that lists only the outputs but omits conditions may still lose precision on the reciprocal or exponential edge case.

A computation prompt rewards an efficient sequence. If no simplification is needed, split the sum directly and use one line for the results. If a quotient or product is present, show the algebra before the integral line. Do not scatter simplifications through the answer, because the marker must be able to see which expression is being integrated at each stage.

A verification prompt has a different target: differentiate the proposed result. Do not spend time solving the integral again. Show the derivative, cancel the exponential logarithm factor if present, and state that the result equals the given integrand. If a hypothesis is part of the formula, state it before the calculation.

### Choosing how much working to show

For a one-term power integral, a single transformation line may be enough: increase the exponent, divide by the new exponent, add $C$. For a mixed sum, explicitly show the term split at least once. For a quotient, include the division or factorization. For a proof, include the derivative calculation. The required work depends on the reasoning tested; writing the same full explanation for every elementary term wastes time without adding mathematical evidence.

When a coefficient sign is potentially delicate, preserve it until the final simplification. For example, write “negative coefficient times the negative primitive of sine” before converting it to a positive cosine term. This makes the sign auditable and earns partial credit even if a later arithmetic slip occurs.

## 2. Theorems, Lemmas, and Analytical Properties

### Compact recall table for timed work

For $n\ne-1$, integrate $x^n$ by increasing the exponent to $n+1$ and dividing by $n+1$. Treat $1/x$ separately as $\ln|x|$ on a nonzero interval. For $a>0$, $a\ne1$, integrate $a^x$ as $a^x/\ln a$; the special case $e^x$ returns itself. For the trigonometric formulas, retain the following pairings and signs:



$$
\cos x\mapsto\sin x,\qquad
\sin x\mapsto-\cos x,
$$





$$
\sec^2x\mapsto\tan x,\qquad
\sec x\tan x\mapsto\sec x,
$$





$$
\csc x\cot x\mapsto-\csc x,\qquad
\csc^2x\mapsto-\cot x.
$$



Every arrow denotes an antiderivative plus one arbitrary constant in the final expression. “Cosec” is the same as “cosecant,” commonly abbreviated $\csc$. The exponent 2 applies to the whole trigonometric function.

### Fast classification tests

A power has the variable as its base and a fixed exponent. An exponential has a fixed positive base and the variable in the exponent. The reciprocal is the power with exponent negative one and must be routed to the logarithm formula. A trigonometric term must match an entire listed function, square, or product. The function name alone is not enough: $\sec x$ is not $\sec^2x$, and $\csc x$ is neither $\csc^2x$ nor $\csc x\cot x$.

For a sum, the outside signs define the separate terms. A coefficient such as $-4$ stays attached while the antiderivative sign is applied. For example, a negative coefficient on a formula that itself has a negative sign produces a positive coefficient. Keep these two signs separate until the multiplication is performed.

### Structural properties available under exam conditions

The integral of a sum is the sum of the integrals; the integral of a difference is the difference of the integrals. A fixed coefficient can be taken outside. Together these statements permit term-by-term integration of any finite linear combination of the listed forms. One arbitrary constant suffices because the sum of finitely many arbitrary constants is still arbitrary.

These properties do not extend to products. A polynomial product can be expanded by algebra and then integrated as a sum, but the original factors cannot simply receive separate antiderivatives. Nor can a variable factor be moved outside as if it were fixed. A correct classification is worth more than a forced formula.

### Conditions that should appear with a formula

When writing the general power rule, include $n\ne-1$. When writing the exponential rule, indicate $a>0$ and $a\ne1$. If using $\ln|x|$, note that the integrand excludes zero; if the setting assumes positive $x$, $\ln x$ is equivalent. If common factors are cancelled, the original denominator's zero remains outside the domain. These conditions are brief, but they prevent mathematically incomplete claims.

### Differentiation as the universal check

The check is especially efficient for a formula-recall section. Differentiate the candidate: a power must return its original exponent and coefficient; the logarithm returns $1/x$; the exponential denominator cancels the derivative's $\ln a$; and the six trigonometric results return their matching patterns. The constant vanishes. A single derivative check can catch a sign or coefficient error even when the answer looks familiar.

### A mnemonic that preserves exceptions

Recall the algebraic pair as “raise and divide” for ordinary powers, followed by the reciprocal exception. This ordering is important: first inspect the exponent, then choose a formula. Do not recite the power rule blindly and only afterward notice a zero denominator. For exponentials, remember “same base power, divide by log of base”; then check that the base is positive and not one. The special base $e$ is the case where that logarithm equals one.

For trigonometric forms, group by the derivative being reversed rather than by a vague memory of names. Sine and cosine form one pair; tangent and secant form two positive pairs; cosecant and cotangent form the two negative pairs. Then verify the match: the integrand $\csc x\cot x$ corresponds to $-\csc x$, while $\csc^2x$ corresponds to $-\cot x$. Interchanging these two is a content error even if the negative sign is retained.

### Marking implications of correct classification

If a problem contains six terms and five are integrated correctly, a clear term-by-term layout lets the marker award those five portions even if the sixth is wrong. If the entire expression is manipulated in one opaque line, a single error can make all later terms hard to assess. Separate notation is not mere neatness; it exposes the independent decisions that carry method credit.

A useful compact alignment is to put each integrand term directly above or beside its antiderivative term. This is especially effective for mixed powers and trigonometric terms, where a sign may change. The final derivative check then confirms the alignment as a whole.

## 3. Formal Proofs, Derivations, and Methods

### Showing that a formula is valid

When asked to verify an antiderivative formula, differentiate its right-hand side. For the power rule, write the coefficient produced by differentiation explicitly:



$$
\frac{d}{dx}\left(\frac{x^{n+1}}{n+1}+C\right)
=\frac{(n+1)x^n}{n+1}=x^n,
$$



which requires $n\ne-1$. This short derivation explains both the formula and its exception. At the exceptional exponent, write $x^{-1}=1/x$ and use $\frac{d}{dx}\ln|x|=1/x$ on intervals excluding zero.

For the exponential result, show that differentiating $a^x/\ln a$ gives $a^x\ln a/\ln a=a^x$. State $a>0$ and $a\ne1$ so the expression and division are valid. For the trigonometric rules, differentiate the proposed result using the known derivative pair. In particular, show the negative sign explicitly for $-\cos x$, $-\csc x$, and $-\cot x$ where appropriate. Avoid asserting that the signs are “obvious”; the derivative line is the justification.

### Proving the combination rules

If $F'=f$ and $G'=g$, then $(F+G)'=f+g$ and $(F-G)'=f-g$. Likewise, for a constant $k$, $(kF)'=kf$. These identities prove the addition, subtraction, and constant-multiple rules. For a finite sum, repeat the two-term rule. On a common interval, the difference between any two resulting primitives has zero derivative and is constant, so one final $C$ gives the complete family.

This proof is useful in a theory question and also clarifies the permissible exam manipulation. Splitting a sum is valid because of derivative linearity; splitting a product is not licensed by the same argument. The proof should not be replaced by a memorized slogan if the question specifically requests justification.

### Showing an algebraic simplification

For a quotient over $x$, display the divided terms. For instance,



$$
\frac{5x^3-2x^2+3}{x}=5x^2-2x+\frac3x,
$$



for $x\ne0$. Then integrate the simplified expression. This written line earns the algebraic step and reveals the logarithmic term. If the numerator factors, show the factorization before cancellation and note any excluded denominator value.

For a polynomial product, expansion is the safest step. If a later derivative check disagrees, compare the expansion first; a calculus result can be internally correct for an incorrectly expanded polynomial. Keeping the algebra line separate helps locate that kind of error.

### Sign control in a long sum

Use a coefficient ledger. For each term, record the original coefficient, the basic antiderivative, and the resulting coefficient after multiplication. For an integrand term $-6\sin x$, the coefficient is $-6$ and the basic antiderivative is $-\cos x$, so the result is $+6\cos x$. For $-6\csc^2x$, the basic antiderivative is $-\cot x$, again yielding $+6\cot x$. For $-6\csc x\cot x$, the basic antiderivative is $-\csc x$, yielding $+6\csc x$. The same numerical coefficient can therefore produce different functions but the same sign outcome.

This ledger is more reliable than deciding the final sign from the appearance of the original term. Apply the formula sign first, multiply, and then simplify. A final derivative check verifies the sign independently.

### Time-efficient checking

If there are many terms, differentiate the whole final expression term by term. There is no need to re-derive every formula if the question only requests an antiderivative. However, the check should cover every distinct type at least once: a power, a reciprocal, an exponential, and each trigonometric pattern actually used. Confirm the coefficient and sign for each. If the expression was simplified algebraically, verify that equality separately.

A useful compact layout is: original integral; algebraic rewrite if needed; split and apply rules; final antiderivative with one $C$; short derivative check. This layout is both economical and logically complete.

### Mark scheme for the representative mixed-form calculation

For an integral containing a power, a reciprocal, an exponential, and a trigonometric term, a transparent marking sequence can allocate one point for splitting the terms, one for the power rule, one for routing the reciprocal to the logarithm, one for the exponential denominator, one for the trigonometric sign, and one for the final constant. If algebraic simplification is required, award an additional step for that rewrite and keep it separate from the formula marks.

This allocation explains how to protect partial credit. Even if the reciprocal is incorrectly treated as a power, the correctly integrated polynomial terms should remain visible. Even if a sign is wrong on one trigonometric term, the remaining direct matches are independently checkable. Write one term at a time rather than combining all coefficient changes mentally.

### Method for finding an error efficiently

When comparing a proposed answer with the integrand, differentiate only the relevant antiderivative term first. If the power term returns a multiple of the right power, adjust its coefficient. If it returns the wrong exponent, correct the power change. If a logarithm is missing for the reciprocal, replace only that term. If a trigonometric sign is reversed, use the matching derivative identity. This local repair is faster and safer than discarding an otherwise correct multi-term answer.

A useful error report states three things: the incorrect claim, the derivative that disproves it, and the corrected expression. For example, “$x^5/4$ is not a primitive of $x^4$, because its derivative is $5x^4/4$; the correct term is $x^5/5$.” This is specific, verifiable, and directly tied to the rule.

### Showing one arbitrary constant

If a response writes $C_1+C_2+C_3$ after a sum, explain that the sum of constants is still arbitrary and combine it as $C$. If coefficients multiply those constants, their combination remains a fixed scalar on the interval. This simplification is part of presenting the complete family, not a way of choosing one particular primitive.

## 4. Representative Worked Examples and Solutions

### Problem 1: A five-family direct integral

Evaluate $\int(x^7-3x^2+2/x+5e^x-4^x)\,dx$. A clear marking sequence is: split the five terms; recognize the reciprocal separately; apply the power, logarithm, natural-exponential, and general-exponential formulas; preserve the subtraction before the last term; add one constant.

The result is



$$
\frac{x^8}{8}-x^3+2\ln|x|+5e^x-\frac{4^x}{\ln4}+C.
$$



For a five-mark scheme, one mark can be assigned for correct decomposition, three for the three rule groups and coefficient arithmetic, and one for the final constant and sign. A derivative check returns $x^7-3x^2+2/x+5e^x-4^x$. The final term is negative because the original integral contained minus $4^x$; the formula itself is positive.

### Problem 2: Trigonometric sign discrimination

Find $\int(4\sec^2x-3\sin x+2\csc x\cot x-5\csc^2x)\,dx$. Match each complete pattern, then multiply coefficients by formula signs. The terms become $4\tan x$, $3\cos x$, $-2\csc x$, and $5\cot x$. Therefore



$$
4\tan x+3\cos x-2\csc x+5\cot x+C
$$



is the answer. The positive $3\cos x$ results from the two negative signs in the coefficient and sine rule. The positive $5\cot x$ results from the negative coefficient and the negative cosecant-squared rule. Differentiating confirms all four terms, including the negative $3\sin x$.

A common wrong answer changes the second term to $-3\cos x$. Its derivative is $+3\sin x$, opposite the required term. A second common error leaves $-5\cot x$; its derivative is $+5\csc^2x$, while the integrand requires $-5\csc^2x$. Those derivative comparisons identify exactly which sign failed.

### Problem 3: Quotient simplification with a logarithm

Evaluate $\int\frac{6x^3+4x^2-2x+7}{x}\,dx$. Divide each numerator term by the denominator:



$$
\frac{6x^3+4x^2-2x+7}{x}=6x^2+4x-2+\frac7x,
$$



for $x\ne0$. Integrating gives



$$
2x^3+2x^2-2x+7\ln|x|+C.
$$



A marking breakdown can award one mark for the division, one for termwise separation, two for the power and reciprocal results, and one for the constant. If a learner writes $7x^{-1}$ as the antiderivative of $7/x$, differentiation yields $-7/x^2$, not $7/x$; the logarithm is required.

### Problem 4: Cancellation while retaining the original domain

Find an antiderivative of $\frac{x^2+2x-3}{x-1}$. Factor the numerator as $(x+3)(x-1)$. For $x\ne1$, cancel $x-1$ to obtain $x+3$. The antiderivative is $x^2/2+3x+C$, valid on either interval that avoids $x=1$.

A complete solution shows the factorization and cancellation, not merely the simplified answer. The derivative is $x+3$, equal to the original quotient wherever defined. The cancelled point remains excluded from the domain of the original expression. This is a frequent place where a solution is computationally right but analytically incomplete.

### Problem 5: Expansion before applying the power rule

Integrate $(2x-3)(x^2+2x-1)$. Expand carefully:



$$
(2x-3)(x^2+2x-1)=2x^3+x^2-8x+3.
$$



Now integrate the four terms to obtain



$$
\frac{x^4}{2}+\frac{x^3}{3}-4x^2+3x+C.
$$



A useful marking line is the expansion itself. If the expansion had a wrong middle coefficient, every later integration could be flawless and still answer the wrong integrand. Differentiate the result to recover the expanded polynomial, then multiply the factors to confirm the polynomial corresponds to the question.

### Problem 6: Recovering a missing coefficient

A student claims that $\int 3x^4\,dx=3x^5/4+C$. Diagnose and correct the work. Differentiation of the claimed result gives $15x^4/4$, so the coefficient is too large by a factor of $5/4$. The new exponent is five; dividing by five gives $3x^5/5+C$. Differentiating that expression returns $3x^4$.

The diagnosis earns more than just supplying the corrected answer: it identifies the rule, the exact calculation that failed, and the verification. When asked to correct an error, explicitly state why the proposed answer fails rather than silently replacing it.

### Problem 7: A zero condition after integrating

Consider the exercise “if $\int(3x^2+2x-12)\,dx=0$, find the values of $x$.” The basic primitive without a free constant for the zero-finding step is $x^3+x^2-12x$. Factor it as $x(x^2+x-12)=x(x+4)(x-3)$. The roots are $x=0,-4,3$.

The integration is the first assessed step; factoring and solving are subsequent algebra. If the integral is treated as the full family $x^3+x^2-12x+C$, its roots depend on $C$. In a question explicitly asking for zeros of the integrated expression, follow the stated convention or clarify whether a particular primitive is intended. Do not mix an arbitrary constant into a fixed polynomial equation without acknowledging the change.

### Problem 8: A compact proof request

Verify $\int a^x\,dx=a^x/\ln a+C$. State $a>0$ and $a\ne1$. Differentiate the right side:



$$
\frac{d}{dx}\left(\frac{a^x}{\ln a}+C\right)
=\frac{a^x\ln a}{\ln a}=a^x.
$$



The nonzero denominator is justified by $a\ne1$. A response that only repeats the formula does not demonstrate verification; a response that omits the condition leaves a division-by-zero case unaddressed. This is a complete short proof with the essential hypothesis and no unnecessary detour.

### Problem 9: A product followed by a basic-formula answer

Find $\int(2x+3)(x-2)\,dx$. First expand: $(2x+3)(x-2)=2x^2-x-6$. Then integrate the three powers to obtain



$$
\frac23x^3-\frac12x^2-6x+C.
$$



A clear marking split is one point for the correct expansion, one for separating the resulting terms, one for the $x^2$ integral, one for the $x$ and constant integrals, and one for $+C$. A common expansion error is to write $2x^2+?x-6$ without combining the two cross-products. Check the coefficient: $-4x+3x=-x$. Differentiation of the final answer returns $2x^2-x-6$.

### Problem 10: Several powers hidden in a numerator

Evaluate $\int\frac{2x^3+5x^2+8x+9}{x}\,dx$. Divide term by term to get $2x^2+5x+8+9/x$. Integrate to obtain



$$
\frac23x^3+\frac52x^2+8x+9\ln|x|+C.
$$



The marking-critical decision is the last quotient term, $9/x$. It is not a constant and does not integrate to $9x$; it produces the logarithm. Differentiating $9\ln|x|$ gives $9/x$, while differentiating the other terms recovers the polynomial part. The original integrand excludes $x=0$.

### Problem 11: Trigonometric formula recall under mixed signs

Evaluate $\int(3\cos x-4\csc x\cot x+5\csc^2x)\,dx$. The cosine term gives $3\sin x$. The second term has a negative coefficient and the formula for cosecant times cotangent also has a negative sign, so it gives $+4\csc x$. The third term uses the negative cotangent formula, yielding $-5\cot x$. The result is



$$
3\sin x+4\csc x-5\cot x+C.
$$



A marker can see all three choices directly. The derivative of $4\csc x$ is $-4\csc x\cot x$, restoring the original negative term; the derivative of $-5\cot x$ is $5\csc^2x$. This is a compact example where the coefficient sign and formula sign must both be handled.

### Problem 12: Solving after integrating a linear function

For $\int(2x+3)\,dx=0$, a primitive without an added free constant for the root-finding step is $x^2+3x$. Set it equal to zero and factor: $x(x+3)=0$. Hence $x=0$ or $x=-3$. The algebraic roots follow only after integration; solving $2x+3=0$ would answer a different question.

If the full family is retained, $x^2+3x+C=0$, the roots depend on $C$. A careful response follows the intended convention of the problem and does not claim the roots are independent of a free constant. In a marking scheme, one point belongs to the primitive, one to forming the zero equation, and one to factoring or solving it.

### Problem 13: Correcting three proposed answers

Assess the following claims: (i) $\int x^{-1}dx=1+C$; (ii) $\int 4^x dx=4^x/4+C$; (iii) $\int\sin x dx=\cos x+C$. Each fails a derivative test. The derivative of $1+C$ is zero, not $1/x$. The derivative of $4^x/4$ is $4^x\ln4/4$, not $4^x$. The derivative of $\cos x$ is $-\sin x$, not $\sin x$.

The corrections are respectively $\ln|x|+C$, $4^x/\ln4+C$, and $-\cos x+C$. For each item, the full-credit response names the mismatch and supplies the corrected expression. Merely marking “wrong” does not show the mathematical reason.

### Problem 14: A mixed trigonometric and algebraic expression

Evaluate $\int(2x^5-3\cos x+4\sec^2x-2\csc x\cot x)\,dx$. Split four terms. The power contribution is $x^6/3$. The cosine contributes $-3\sin x$. The secant-squared term contributes $4\tan x$. The negative coefficient on cosecant-cotangent combines with the formula's negative sign to give $+2\csc x$. Thus



$$
\frac{x^6}{3}-3\sin x+4\tan x+2\csc x+C.
$$



The check is $2x^5-3\cos x+4\sec^2x-2\csc x\cot x$. A marker can award each term independently if the working keeps the signs visible. The final positive cosecant term is a deliberate sign test, not an accidental simplification.

### Problem 15: An algebraic quotient with a nonunit denominator factor

Find an antiderivative of $\frac{2x^2+7x+3}{2x+1}$. Factor the numerator: $(2x+1)(x+3)$. For $x\ne-1/2$, cancel the factor and integrate $x+3$, obtaining $x^2/2+3x+C$. Show both the factorization and the excluded point. Differentiating gives $x+3$, which equals the original fraction wherever the denominator is nonzero.

A common error is to cancel only the leading coefficients and claim the quotient is $x+3$ without displaying the matching factorization. The factorization proves the exact simplification; the domain note preserves the original function's definition.

### Problem 16: A complete formula verification with an exceptional case

Verify the pair for the reciprocal and explain why it is not obtained from the power formula. For $x\ne0$, differentiate $\ln|x|+C$ to obtain $1/x$. Attempting the power rule with exponent $-1$ would require dividing by zero, so its hypothesis explicitly excludes this exponent. The logarithm is therefore both the correct antiderivative and the reason the power-rule restriction is necessary.

A complete short response has three parts: state the exceptional exponent, differentiate the logarithm on its domain, and conclude that the two formulas cover separate cases. Writing only the logarithmic answer may be sufficient for a computation prompt but not for a question asking why the exception occurs.

### Problem 17: A four-term polynomial and natural exponential

Integrate $2x^5+3e^x+4x+5$. Separate the four terms. The power contribution is $2x^6/6=x^6/3$; the natural exponential contributes $3e^x$; the linear term contributes $2x^2$; and the constant contributes $5x$. The final result is



$$
\frac{x^6}{3}+3e^x+2x^2+5x+C.
$$



A five-mark layout can award one point for splitting and identifying the four basic forms, one for the fifth-power adjustment and coefficient, one for $e^x$, one for the two polynomial terms, and one for the constant and final $C$. A tempting error is to integrate the constant 5 as another constant; its antiderivative is $5x$. Differentiation returns $2x^5+3e^x+4x+5$ exactly.

If the solution is written as separate primitives with four constants, combine them into one. This presentation makes clear that the answer is the complete family rather than four unrelated families of shifts. The example is especially useful for checking the $n=0$ case of the power rule: the constant term is $5x^0$, so increasing the exponent gives $5x^1/1$.

## 5. Mathematical Extensions, Limits, and Common Errors

### Mark-losing errors tied to these formulas

**The reciprocal is treated as an ordinary power.** A student writes $\int x^{-1}dx=x^0/0$. This is undefined. The correct decision is to identify the exceptional exponent first and use $\ln|x|+C$. If the domain is explicitly positive, $\ln x+C$ is equivalent.

**The exponent rises but the divisor is forgotten.** For $x^6$, writing $x^7+C$ differentiates to $7x^6$. The divisor seven is essential. The repair is to divide by the new exponent, not merely to change the power.

**The old exponent is used as the denominator.** For $x^3$, $x^4/3$ differentiates to $4x^3/3$. The correct denominator is four. A quick derivative check diagnoses the exact coefficient error.

**The exponential base is placed in the denominator.** Writing $a^x/a$ does not undo the factor $\ln a$ created by differentiation. Use $a^x/\ln a$. If $a=1$, recognize the integrand as constant rather than applying a zero denominator.

**The sine sign is copied from the derivative of cosine incorrectly.** The derivative of cosine is negative sine, so an antiderivative of positive sine is negative cosine. A candidate of positive cosine returns negative sine and fails.

**Cosecant signs are reversed.** The derivatives of cosecant and cotangent are both negative in their basic forms. Therefore the antiderivatives of cosecant-cotangent and cosecant-squared carry negative signs. Test by differentiating $-\csc x$ and $-\cot x$.

**A variable is extracted as a coefficient.** In an integral with respect to $x$, only fixed quantities may be pulled outside. Writing $\int x\cos x\,dx=x\int\cos x\,dx$ is invalid because $x$ varies and the constant-multiple proof no longer applies.

**A product is split without algebra.** Linearity handles sums, not products. Expand a polynomial product first; do not multiply separate antiderivatives. A term that remains outside the basic list cannot be solved by pretending it is a sum.

**The constant is absent or repeated.** Omitting $+C$ loses the family of primitives. Writing one arbitrary constant for every term is not wrong during working but is needlessly confusing; combine them into one final $C$.

### How to allocate time in a multi-term problem

Spend the first few seconds identifying the variable and marking term boundaries. Use a short algebra line if expansion, division, or cancellation is required; that line prevents downstream confusion. Then write one antiderivative per term, preserving the original coefficient. Do not re-derive a basic formula unless asked. Reserve the final check for terms most likely to go wrong: the reciprocal, a general exponential, and any trigonometric term with a negative formula sign.

For a problem with six terms, a compact working table can list “integrand term,” “rule,” and “result.” This is useful when several families occur together because each sign and coefficient remains visible. After the table, combine results, append one $C$, and differentiate the result. The table should be a calculation aid, not a substitute for showing any algebra needed to produce the terms.

### Reading unusual wording carefully

When asked to “state the formula,” include its exception or base condition. When asked to “show that” a formula holds, provide a derivative calculation. When asked to “integrate” a sum, show the split at least once. When asked to “find the values of $x$” after an integral is set equal to zero, distinguish the chosen primitive from the full arbitrary family. These small wording differences change what must appear in the response.

If a question provides an antiderivative and asks whether it is correct, differentiate the proposed expression rather than trying to integrate the integrand again from memory. If it asks for the integrand corresponding to a primitive, differentiate directly. In both directions, the derivative relation is the anchor.

### Specific self-test and answer audit

For $\int(5x^{-4}-3\sin x+2\cdot7^x)\,dx$, the power term becomes $-5x^{-3}/3$, the sine term becomes $3\cos x$, and the exponential becomes $2\cdot7^x/\ln7$. Append $C$. Differentiation returns $5x^{-4}-3\sin x+2\cdot7^x$.

For $\int(2\csc^2x-4\sec x\tan x)\,dx$, the result is $-2\cot x-4\sec x+C$. Differentiating the first term returns $2\csc^2x$; differentiating the second returns $-4\sec x\tan x$.

For $\int(3x^2+6x+3)/x\,dx$, divide first to obtain $3x+6+3/x$. The primitive is $3x^2/2+6x+3\ln|x|+C$. The quotient step and the reciprocal step are both necessary; treating the whole numerator as a single power would miss the logarithm.

### Final answer standard

A full-credit final answer is an antiderivative of the exact simplified integrand, has the correct signs and coefficients, contains one arbitrary constant, and respects the domain. When a transformation was required, the transformation is shown. When a formula proof was requested, differentiation is shown. When the expression is outside the direct list, no unsupported property is claimed.

This standard is deliberately specific to basic-formula integration. It rewards not only the final expression but also the decisions that make it valid: classify the term, respect the exceptional case, use linearity correctly, preserve algebraic restrictions, and verify by differentiating. Those are the habits that distinguish a reliable solution from a pattern guessed by appearance.

### A question-specific time plan

For a short direct integral, do not spend the answer period re-proving all ten formulas. Use the first pass to classify terms, the second to compute, and the last to check. A quotient question needs extra time for the algebraic division; a cancellation question needs an explicit domain note; a proof question needs a derivative line. Allocate time according to the actual reasoning rather than giving every question the same generic procedure.

If a multi-term expression contains one unfamiliar-looking term, isolate it mentally instead of letting it delay the rest. Integrate every term that clearly matches a formula, then decide whether the remaining term can be simplified by allowed algebra. This protects correct work and clarifies exactly what remains unresolved. It is not permission to guess the unmatched term.

### Specific partial-credit repairs

If the power exponent is correct but the coefficient is not, retain the term and correct only its divisor. If the power rule was incorrectly used at exponent negative one, replace that term with the logarithm while leaving other terms unchanged. If a trigonometric sign is reversed, differentiate the one candidate term and change its sign. If the exponential denominator is missing, insert $\ln a$ and confirm $a\ne1$. This targeted repair approach is particularly valuable in a question with several independent integrand terms.

When the algebraic rewrite is incorrect, redo that step before correcting the integration. A derivative can match an incorrectly simplified expression perfectly and still fail to match the question. For example, after dividing a numerator by $x$, multiply the resulting terms by $x$ mentally to check that the original numerator is restored.

### Interpreting restrictions in a short answer

A domain statement can be brief but should be accurate. For a reciprocal logarithm, state $x\ne0$ or “on any interval not crossing zero.” For cancellation of $x-r$, state that $x=r$ remains excluded if it was excluded originally. For exponential rules, state that $a>0$ and $a\ne1$. These qualifications are not extra integration techniques; they are part of the formula's validity.

A short answer may not need a full discussion of every trigonometric singularity unless the problem asks for a domain. However, the candidate should be interpreted on intervals where all expressions exist. If the integrand has an explicit singularity, do not claim a primitive is valid through it.

### A compact review set with outcomes

1. Integrate $8x^3-6x^{-2}$. The result is $2x^4+6x^{-1}+C$. The negative power coefficient is divided by the new exponent $-1$.
2. Integrate $2\cdot5^x+3e^x$. The result is $2\cdot5^x/\ln5+3e^x+C$.
3. Integrate $-4\sin x+2\sec^2x$. The result is $4\cos x+2\tan x+C$.
4. Integrate $(x^2+3x+2)/(x+1)$. Cancel to $x+2$ for $x\ne-1$, giving $x^2/2+2x+C$ on the original domain.

Each answer can be audited by differentiating. The set tests the ordinary power, negative-power coefficient, base logarithm, trigonometric sign, and cancellation restriction without introducing a new technique.

### Full-credit response checklist

Before submitting, confirm that the variable is clear from the differential; the integrand was split only by addition and subtraction; any product or quotient was simplified by valid algebra; the reciprocal was handled separately from other negative powers; the exponential divisor is the logarithm of its base; the trigonometric pattern and sign are exact; and one arbitrary constant is included. If an expression was simplified, check both that simplification and the derivative of the result.

This checklist is deliberately tied to the failure modes of these basic formulas. It catches the errors most likely to cost a method or accuracy mark and keeps the response focused on the mathematics actually tested.

### Marking rubric for a seven-term response

For an integral containing seven separate basic terms, a practical rubric can assign one mark for correct term separation, one for each of the first five formula applications, one for the final trigonometric sign, and one for the single constant and readable simplified answer. If the question includes an algebraic rewrite, its mark should be shown separately rather than hidden inside the formula count. The exact allocation varies by question, but the reasoning units remain independent.

To preserve those units, write the transformed integrand on its own line, then align each primitive term with it. If one term fails, the rest of the answer remains assessable. A single unexplained final expression may not reveal whether the solver understood the exceptional reciprocal or merely copied a pattern.

### Diagnosing errors in order of likelihood

When a derivative check fails, compare powers first, then coefficients, then signs. A wrong power indicates the exponent adjustment. A correct power with a numerical factor indicates the denominator or coefficient extraction. Correct algebra with a reversed sign points to a trigonometric identity or a subtraction sign. A missing logarithm points to the reciprocal exception. An exponential term with the right base but wrong factor points to $\ln a$.

If all term derivatives match but the expression is still not the original integrand, revisit the algebraic simplification. If the derivative matches and the constant is missing, the particular function is correct but the indefinite family is incomplete. If the derivative matches only away from a cancelled point, state the interval restriction rather than claiming equality everywhere.

### Two-minute final review for this topic

Use the first half-minute to inspect the term structure and mark any $1/x$ or $a^x$. Use the next minute to apply formulas and simplify. Use the last half-minute to check the highest-risk signs and coefficients, add one $C$, and inspect the domain. For a proof or error-correction question, reserve that time for a derivative line that explicitly identifies the mismatch. This schedule is tailored to the short computations here; a quotient requiring factorization deserves more algebra time than a direct sum.

The final review should not repeat the entire derivation. It should test the likely failure points: did the reciprocal become a logarithm, did the general exponential acquire $\ln a$, did sine or cosecant introduce a minus sign, did an outside coefficient survive, and is the arbitrary constant present? Those checks target the actual marks at risk.