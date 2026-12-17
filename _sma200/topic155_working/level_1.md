## 1. Foundational Concepts, Definitions, and Axioms

Imagine a water tank with a transparent side and a tap whose flow changes from moment to moment. If you watch the water level rise, you can describe how quickly it is rising at each instant. Now reverse the puzzle: suppose a careful log gives you the changing rate of rise, but not the water level itself. You want to reconstruct a possible history of the level. Integration is the mathematical idea behind that backward reconstruction. A rate is given; a changing quantity that could have produced that rate is sought.

The analogy has an important limitation. A rate log alone cannot tell you how much water was already in the tank at the beginning. Two tanks can rise at exactly the same rate while one starts higher than the other. The difference between their levels stays constant. In the same way, several functions can have the same derivative; they differ only by a fixed amount. So reversing a rate gives a family of possible functions, not one uniquely located curve. The extra fixed amount is represented by the constant of integration, introduced more formally below.

A second everyday picture is walking along a road while a companion records your speed. If your position is known at every instant, differentiation describes the speed. If the speed is known and you ask for a possible position history, integration reverses that direction of thought. The speed does not reveal the starting marker, but it does reveal how position changes from one moment to another. This is a helpful intuition, not a substitute for the definitions: functions, derivatives, and the variable of change still matter in a mathematical answer.

### From a rate back to a function

Differentiation takes a function and produces its rate of change. Integration, in the basic sense used here, asks which function would produce the given rate when differentiated. For instance, the rate represented by the cosine function is produced by the sine function, because the derivative of sine is cosine. Thus integrating cosine returns sine, with an arbitrary constant added because the starting height or position has not been specified.

The practical habit is to think in both directions. While reading an integral, ask, “What simple function would differentiate to this expression?” After finding a candidate, differentiate it mentally or on paper. If the derivative reproduces the expression inside the integral, the main choice is correct. If it differs by a sign, coefficient, or power, revise the candidate before finalizing the answer.

### Why a constant remains unknown

A fixed number does not change when the input changes. Its derivative is zero. Therefore, adding a fixed number to any antiderivative leaves the derivative unchanged. If one function has the required rate, every vertical shift of it has that same rate. The integration constant records all those equally valid choices in one compact symbol. It is not a number that must be calculated from the integrand; no particular value is preferred unless an additional condition is supplied, and such conditions are not part of these basic indefinite-integral questions.

It is useful to distinguish “unknown” from “forgotten.” The constant is unknown because the rate genuinely contains no information about the original vertical position. Leaving it out does not select a clever simpler solution; it incorrectly claims that only one member of the family exists. Add the constant after integrating the whole expression.

### What counts as a basic integration task

The focus is a collection of direct reverse-derivative pairs. Some involve powers of the input, one involves its reciprocal, two involve exponential functions, and five involve familiar trigonometric expressions. The expressions are often combined by addition or subtraction and multiplied by fixed numbers. Those combinations can be separated into manageable pieces because differentiation acts linearly on sums and constant multiples.

A problem may also need a small algebraic preparation before a formula becomes visible. A product can be expanded, a numerator can be divided term by term by a simple denominator, or common factors can be cancelled where the original expression permits it. These are ordinary algebra steps, not new integration rules. After simplifying, each surviving term should match one of the known reverse-derivative pairs.

Do not infer that every expression has a formula in this short list. For example, a product of two functions cannot automatically be integrated by integrating each factor separately. Nor does a visible function inside another function automatically fit one of the direct pairs. The useful beginner question is narrower: after safe algebraic simplification, does each term match a listed formula, and can the terms be handled separately by linearity?

### A beginner's mental checklist

Before calculating, identify what the variable is and what expression is being integrated. Notice whether the integrand is a single basic function or a sum. Look for fixed numerical factors, which may be carried through the calculation. Check whether a reciprocal needs its logarithm rule rather than the ordinary power rule. For trigonometric terms, identify the whole pattern: cosine, sine, secant squared, secant times tangent, cosecant times cotangent, or cosecant squared. Similar-looking names do not make different functions interchangeable.

As you work, keep the integration instruction attached to its differential. At the end, include one arbitrary constant, then use differentiation as a check. This simple routine builds reliability: recognize the pattern, apply its matching rule, respect signs and coefficients, and test the result in the forward direction. Each step has a clear purpose, so even a longer-looking sum remains a set of small, understandable choices.

## 2. Theorems, Lemmas, and Analytical Properties

### The integral instruction and its parts

The symbol ∫ announces integration. In an expression such as ∫ $f(x)$ $dx$, the function $f(x)$ is called the integrand, meaning the function being integrated. The letters $dx$ identify that $x$ is the variable with respect to which the reverse-derivative question is asked. The integral sign and differential belong together: omitting $dx$ leaves the variable unclear. The historical shape of the integral sign is associated with a stretched S for summation, but for calculations here it is best read simply as “integrate.”

An answer is a function, or more precisely a family of functions, whose derivative is the integrand. The notation + $C$ at the end represents the arbitrary constant. Some books use $c$ rather than $C$; the letter is only a label. It is the same idea whether the original examples write $c$, $C$, or a different capital letter. Do not mistake the letter for an extra variable inside the formula.

### Algebraic reverse-derivative pairs

For a power of $x$, increase its exponent by one and divide by the new exponent. Thus the integral of $x$ to the power $n$ is $x$ to the power $n$ plus one divided by $n$ plus one, with a constant added, provided $n$ is not negative one. The restriction matters because it prevents division by zero. If $n$ is zero, the rule says that integrating 1 gives $x$ plus a constant. If $n$ is a positive integer, it produces the familiar sequence of higher powers. If $n$ is negative or fractional, the same power pattern still applies unless the exponent is exactly negative one.

For example, the integral of $x$ to the fourth power is $x$ to the fifth power divided by five, plus a constant. The integral of $x$ to the power negative three is $x$ to the power negative two divided by negative two, plus a constant. Rewriting a reciprocal as a negative power can make the exponent easier to see, but the exceptional exponent must be checked before using the power pattern.

The reciprocal of $x$ is the exceptional case. Its integral is the natural logarithm of the absolute value of $x$, plus a constant, on any interval that does not cross zero. For positive $x$, this is commonly written as $\ln x$ plus a constant. The absolute value form explains why the rule also works on a negative interval: the derivative of $\ln|x|$ is $\frac{1}{x}$ wherever $x$ is nonzero. The logarithm is not a license to include $x=0$, where the original reciprocal is undefined.

### Exponential reverse-derivative pairs

For a positive constant base a other than one, the integral of a to the $x$ is a to the $x$ divided by $\ln a$, plus a constant. The denominator is the natural logarithm of the base, not the base itself. The rule follows because differentiating a to the $x$ multiplies it by $\ln a$; division by $\ln a$ cancels that extra factor. The base must be positive for the real-valued exponential rule, and it must not equal one because $\ln 1$ is zero. If the base equals one, the integrand is simply 1, whose integral is $x$ plus a constant.

The special base e gives a particularly short pair: the integral of $e^x$ is $e^x$ plus a constant, since $\ln e$ equals one. Do not confuse $e^x$ with a general power $x$ to the e; the location of the variable changes the function and its rule.

### Six trigonometric pairs

The integral of $\cos x$ is $\sin x$ plus a constant. The integral of $\sin x$ is negative $\cos x$ plus a constant, because differentiating cosine produces negative sine. This opposite sign is one of the most important facts to remember accurately.

The integral of $\sec^2x$ is tangent $x$ plus a constant. The integral of $\sec x\tan x$ is secant $x$ plus a constant. The integral of $\csc x$ multiplied by cotangent $x$ is negative $\csc x$ plus a constant. The integral of $\csc^2x$ is negative cotangent $x$ plus a constant. The last two signs are negative because the derivatives of cosecant and cotangent carry negative signs.

The words “secant squared” and “cosecant squared” mean the square of the named trigonometric function. They are not the same as secant or cosecant alone. Likewise, secant times tangent and cosecant times cotangent are products of two functions. The listed patterns should be read as complete units: recognize the exact function or product before choosing its antiderivative.

### The constant of integration as a family marker

Every pair above is an indefinite integral, so every final result includes an arbitrary constant. If a sum is split into several pieces, one might temporarily write separate constants for each antiderivative. Their sum is still just one arbitrary constant, so a clean final response uses a single $C$. This keeps the family complete without making the notation cumbersome.

When checking a logarithmic answer, differentiate $\ln|x|$ to recover $\frac{1}{x}$. When checking a general exponential answer, remember that the derivative of $a^x$ is $a^x$ $\ln a$, so the divisor $\ln a$ is essential. For trigonometric answers, check both the function and the sign. These checks are often quicker than memorizing a formula without understanding it.

### Reading the list as pattern matching

The formulas form a small dictionary. One column is the integrand pattern; another is a function whose derivative recreates that pattern. The power rule uses a change in exponent, the reciprocal rule gives a logarithm, the exponential rule divides by the logarithm of its base, and the trigonometric rules reverse standard derivatives. The constant is added after choosing the match.

This way of reading the dictionary avoids two common mistakes. First, it discourages forcing an inapplicable formula onto an unfamiliar expression. Second, it makes the answer verifiable: every candidate is selected because its derivative is known to be the desired integrand. A formula is not a trick to be used blindly; it is a compact statement of a derivative fact.

## 3. Formal Proofs, Derivations, and Methods

### Why sums can be integrated term by term

Suppose two functions add to make the given rate. If one candidate function changes at the rate of the first part and another candidate changes at the rate of the second part, then their sum changes at the sum of those rates. This is the ordinary derivative rule for a sum, read backwards. Therefore the integral of a sum can be found by integrating each term and adding the results. The same reasoning applies to a difference: subtracting one candidate subtracts its derivative as well.

In symbols, the integral of $f(x)$ plus $g(x)$ with respect to $x$ equals the integral of $f(x)$ plus the integral of $g(x)$. The corresponding difference rule replaces addition with subtraction. More generally, repeated use allows a finite sum of terms to be handled one at a time. This does not claim that every possible integrand is easy; it only says that a sum of already manageable pieces can be separated.

### Why a fixed multiplier can be carried through

If a function has derivative $f(x)$, multiplying that function by a constant $k$ multiplies its derivative by $k$. This is the constant-multiple rule for differentiation, reversed. Thus the integral of $k$ times $f(x)$ equals $k$ times the integral of $f(x)$, with the constant of integration understood in the final answer. The word “constant” is essential: a number such as 7 can be taken outside, but $x$ is not a constant with respect to $x$.

For example, the integral of 6 $\cos x$ is 6 $\sin x$ plus $C$. Differentiating that answer gives 6 $\cos x$. The factor 6 remains attached to the antiderivative; it is not divided away or added to the integration constant. If a term has a negative multiplier, that negative sign also remains. The integral of negative 3 $\sin x$ is 3 $\cos x$ plus $C$, because the integral of sine already contributes a negative sign and the two negatives cancel.

### Combining both rules

The addition and constant-multiple rules together say that a fixed linear combination can be integrated term by term. For constants a and b, integrating a $f(x)$ plus b $g(x)$ gives a times an antiderivative of f plus b times an antiderivative of g, followed by one arbitrary constant. Subtraction is included by allowing a negative coefficient.

To see why one constant is enough, imagine temporarily assigning $C_{1}$ to the first antiderivative and $C_{2}$ to the second. The resulting constant part is aC1 + bC2, which is itself just one fixed number for each choice of $C_{1}$ and $C_{2}$. Since all fixed numbers are covered by a single arbitrary $C$, the simplified family needs only one constant. This is why a final answer with many unrelated-looking constants is unnecessary.

### A careful procedure for a mixed expression

First preserve the full integrand while identifying its terms. Then split at addition and subtraction signs that are outside parentheses. Next move only fixed numerical factors outside their own integrals. Match each remaining function to one of the basic formulas. Keep track of any negative signs throughout. Finally collect the terms and add a single constant.

The order matters when an expression is written in an unfriendly way. Before splitting, simplify ordinary algebra if that reveals the basic forms. Expand a product such as ($x$ + 2)($x$ - 3) into a polynomial, then integrate the resulting powers. If a numerator is divided by $x$, divide each term separately so the result may contain powers, constants, and a reciprocal term. If a polynomial numerator factors and shares a factor with the denominator, cancel the common factor only where the original expression is defined; then integrate the simplified expression.

These transformations do not introduce new integration principles. They put the integrand into a shape where the basic formulas and linearity apply. If the algebra does not produce one of the listed patterns, do not pretend that the sum rule or constant rule will solve it. Those two properties reorganize integrals; they do not supply a formula for every function.

### Why the power rule works

Differentiating $x$ to the power $n$ plus one gives $n$ plus one times $x$ to the power $n$. Dividing by $n$ plus one cancels this coefficient, leaving $x$ to the power $n$. Therefore, for $n$ not equal to negative one, $x$ to the power $n$ plus one divided by $n$ plus one is an antiderivative. Adding a constant changes no derivative, so the full family includes $C$.

At $n$ equal to negative one, the coefficient $n$ plus one would be zero, and this calculation cannot be divided through. That is not merely a technical annoyance: the reciprocal has a different reverse derivative, the logarithm. The power rule's exception points directly to the special formula rather than leaving a gap in the formula list.

### Checking a result in the forward direction

Differentiation is the most dependable check because the problem itself asks for a reverse derivative. Differentiate each term of the proposed result. A power should return its original exponent and coefficient; a logarithm should return a reciprocal; an exponential should reproduce its base power; and each trigonometric term should return the exact pattern, including its sign. The arbitrary constant should disappear.

If the resulting derivative is twice the original integrand, a multiplier was mishandled. If one term has the right shape but a negative sign, the trigonometric pair or subtraction sign may have been lost. If the powers differ, the exponent may not have been increased or divided correctly. A written check is especially useful after simplifying a product or quotient because errors can enter before integration begins.

### The boundary of the method

No separate rule here says that the integral of a product is the product of two integrals, or that a variable factor may be pulled outside. The valid linear properties are addition, subtraction, and fixed scalar multiplication. This limitation helps determine when the direct method is appropriate. After algebraic simplification, if the expression is a finite sum of basic forms, proceed term by term; otherwise a different method would be required and is not part of this basic-formula treatment.

## 4. Representative Worked Examples and Solutions

### Example 1: A sum of powers and a reciprocal

Find an antiderivative of 4x cubed minus 6x plus 5 divided by $x$. Read the expression as three terms: 4x cubed, negative 6x, and $5/x$. The last term is a reciprocal, so it needs the logarithm rule rather than the power rule with exponent negative one.

Split the integral and take out fixed coefficients. The first term becomes four times the integral of $x$ cubed; the second becomes negative six times the integral of $x$; and the last becomes five times the integral of $\frac{1}{x}$. The power rule turns the first into four times $x$ to the fourth divided by four, which simplifies to $x$ to the fourth. It turns the second into negative six times $x$ squared divided by two, or negative 3x squared. The reciprocal contributes five $\ln|x|$. Put these together and append one $C$: $x$ to the fourth minus 3x squared plus 5 $\ln|x|$ plus $C$.

Differentiate to check. The first two terms return 4x cubed and negative 6x; the logarithm returns $5/x$. All three original terms reappear. This example shows why classifying each term first is more useful than trying to guess the entire answer at once.

### Example 2: Negative powers without the logarithmic exception

Integrate 3x to the power negative four plus 2x to the power negative two. Both exponents are negative, but neither equals negative one. Raise each exponent by one and divide by the new exponent. The first gives 3x to the power negative three divided by negative three, which is negative $x$ to the power negative three. The second gives 2x to the power negative one divided by negative one, which is negative 2x to the power negative one. Thus an antiderivative is negative $x$ to the power negative three minus 2/$x$ plus $C$.

A common hesitation is to treat every negative exponent as a logarithm. Only exponent negative one produces the reciprocal rule. Check by differentiation: the derivative of negative $x$ to the power negative three is 3x to the power negative four, while the derivative of negative 2x to the power negative one is 2x to the power negative two. The result is exact.

### Example 3: Exponentials with different bases

Find $\int(2\cdot3^x+4e^x)\,dx$. Separate the terms. For the first, the fixed multiplier 2 stays outside, and integrating $3^x$ divides by $\ln3$. For the second, $e^x$ reproduces itself. The answer is



$$
\int(2\cdot3^x+4e^x)\,dx=\frac{2\cdot3^x}{\ln3}+4e^x+C.
$$



Do not divide the first term by 3. The derivative of $3^x$ is $3^x\ln3$; that is why the logarithm of the base appears. Differentiating the displayed answer cancels $\ln3$ in the first term and returns $2\cdot3^x$. The second derivative returns $4e^x$. The full integrand is recovered.

### Example 4: Trigonometric terms with signs

Integrate 5 $\sin x$ minus 3 $\sec^2x$ plus 2 $\csc x\cot x$. The first term becomes negative 5 $\cos x$, because the integral of sine is negative cosine. The second becomes negative 3 $\tan x$, because secant squared integrates to tangent. The third begins with a positive coefficient 2, but the basic cosecant-cotangent formula has a negative sign, so it becomes negative 2 $\csc x$. The complete result is negative 5 $\cos x$ minus 3 $\tan x$ minus 2 $\csc x$ plus $C$.

The sign check is worth doing separately: differentiating negative 5 $\cos x$ gives positive 5 $\sin x$; differentiating negative 3 $\tan x$ gives negative 3 $\sec^2x$; differentiating negative 2 $\csc x$ gives positive 2 $\csc x\cot x$. This confirms that the last negative sign in the antiderivative is necessary.

### Example 5: Expand before integrating

Integrate (2x + 1)($x$ - 4). Multiplying first gives 2x squared minus 7x minus 4. Now the expression is a sum of basic powers. Integrating gives two times $x$ cubed divided by three, minus seven times $x$ squared divided by two, minus 4x, and one constant. In standard form, the answer is (2/3)$x$ cubed minus (7/2)$x$ squared minus 4x plus $C$.

Check by differentiating: the three terms return 2x squared, negative 7x, and negative 4. Expanding is useful because none of the ten direct formulas is stated for an arbitrary product. The polynomial after expansion is the object to which linearity applies.

### Example 6: Divide each numerator term by $x$

Integrate (3x cubed + 2x squared - 5x + 6)/$x$. Divide every term by $x$ to obtain 3x squared plus 2x minus 5 plus $6/x$. The first term integrates to $x$ cubed; the second to $x$ squared; the constant negative five integrates to negative 5x; and the reciprocal contributes 6 $\ln|x|$. The answer is $x$ cubed plus $x$ squared minus 5x plus 6 $\ln|x|$ plus $C$.

The quotient must be simplified term by term. The final numerator term does not become 6x; it becomes $6/x$, which is why the logarithm appears. Differentiate the answer to check each contribution against the simplified integrand.

### Example 7: Cancel a shared factor carefully

Find an antiderivative of ($x$ squared + 4x + 3)/($x$ + 1), where the original fraction is defined. Factor the numerator as ($x$ + 1)($x$ + 3). For $x$ not equal to negative one, cancellation gives $x$ + 3. Integrating this simpler expression gives $x$ squared divided by two plus 3x plus $C$.

The domain note matters: the original expression has a hole at $x=-1$ even though the simplified expression is defined there. The antiderivative formula applies on intervals where the original integrand is defined. The algebraic cancellation reveals the integrand's simple form on those intervals; it does not change the original domain. Differentiation returns $x$ + 3, which agrees with the original fraction wherever that fraction exists.

### Example 8: A full mixed calculation

Integrate



$$
\int(2x^4-3x^{-2}+4\cos x-5e^x)\,dx.
$$



Split the four terms. The power terms give $\frac25x^5$ and $3x^{-1}$, because integrating $-3x^{-2}$ means multiplying by negative three and dividing by the new exponent negative one. The cosine term gives $4\sin x$. The exponential gives $-5e^x$. So the result is



$$
\frac25x^5+\frac3x+4\sin x-5e^x+C.
$$



Check term by term: differentiating $3/x$ is differentiating 3x to the power negative one, which gives negative 3x to the power negative two. The other three terms return the remaining terms. This example tests power, negative exponent, trigonometric, and exponential recognition in one answer without changing the method.

## 5. Mathematical Extensions, Limits, and Common Errors

### Reliable habits that prevent small mistakes

Always begin by identifying the integrand and the variable. In ∫$f(x)$ $dx$, $f(x)$ is what is being integrated and $dx$ tells you the variable. Keep the two symbols together in every setup. When the integrand contains several terms, mark the addition and subtraction signs before applying formulas. Then identify which numbers are fixed coefficients and which parts vary with $x$.

For powers, say the rule aloud: add one to the exponent, then divide by the new exponent. A quick check is to differentiate the proposed result. If the denominator is the old exponent rather than the new one, differentiation will expose the mismatch. If the exponent is negative one, stop before using the power formula and switch to the logarithm rule.

For exponentials, the denominator is $\ln a$. The quickest way to remember it is to look at the derivative of a to the $x$: it contains an extra factor $\ln a$. The special exponential $e^x$ has no visible denominator because $\ln e$ equals one. If a equals one, handle the constant integrand directly rather than dividing by ln one.

For trigonometric formulas, pay particular attention to two negative results: sine integrates to negative cosine, and cosecant times cotangent integrates to negative cosecant. Cosecant squared also integrates to negative cotangent. Writing the formulas as matched pairs and checking them with derivatives is safer than relying on sound or memory alone.

### Errors explained and repaired

**Leaving off the constant.** An antiderivative without $C$ is one valid member of a family, but it is not the complete indefinite integral. Add one $C$ at the end.

**Using the power rule for $\frac{1}{x}$.** Rewriting $\frac{1}{x}$ as $x$ to the power negative one makes the exceptional exponent visible. The power formula would require division by zero. Replace that attempt with $\ln|x|$ + $C$.

**Changing the power but not dividing.** When $x$ squared is integrated, the answer is $x$ cubed divided by three, not just $x$ cubed. Differentiate the candidate: $x$ cubed has derivative 3x squared, so the factor must be corrected.

**Dividing by the original exponent.** For $x$ to the fifth, the new exponent is six; divide by six. Dividing by five is a different operation and fails the derivative check.

**Losing the sign of a term.** The negative sign in the formula for integrating sine is part of the formula. When the integrand also has a negative coefficient, two negatives may produce a positive answer. Keep the coefficient and formula sign visible until simplifying.

**Taking a variable outside.** The constant-multiple rule applies to fixed numbers. In an integral with respect to $x$, $x$ changes, so it cannot be treated like a constant coefficient. A product such as $x$ $\cos x$ is not separated by the simple linearity rule.

**Splitting a product as if it were a sum.** Addition and subtraction allow splitting across terms; they do not permit replacing the integral of a product by a product of integrals. Expand only when ordinary algebra makes the product a sum of basic terms.

**Forgetting a denominator after division.** In a fraction over $x$, divide each numerator term by $x$. A constant numerator term becomes a reciprocal, which integrates logarithmically.

**Cancelling without checking the domain.** A cancelled denominator factor may mark an excluded input in the original fraction. State the simplified form only where the original expression is defined.

### What the formula list does not say

The basic list includes cosine and sine, secant squared, secant times tangent, cosecant times cotangent, and cosecant squared. It does not assert that every other trigonometric expression has an immediate answer from the same list. In particular, do not confuse secant squared with secant alone, or cosecant squared with cosecant alone. A formula for one pattern cannot be transferred to another just because the names are similar.

The same caution applies to exponentials and powers. A variable exponent in $a^x$ is different from a variable base raised to a fixed power. The formula for $a^x$ involves $\ln a$. The power rule concerns $x$ raised to a fixed exponent. Decide which object is fixed and which is the variable before applying a rule.

### A useful final check

After writing an answer, differentiate each term in order. Check that coefficients return correctly, powers return to their starting exponents, the logarithm gives the reciprocal, the exponential multiplier cancels its denominator, and each trigonometric sign produces the original integrand. Confirm that the constant disappears. If the derivative differs, locate the first term that does not match and repair only that term.

This check is especially valuable when an expression has been expanded or simplified first. A correct integration rule cannot repair an earlier algebra error. Comparing the derivative with the simplified integrand checks the integration; comparing the simplified integrand with the original expression checks the algebra. Both comparisons together give a clear audit of the answer.

### Short practice with guided answers

For ∫(7x to the sixth - 2/$x$) $dx$, treat the terms separately. The power term becomes $x$ to the seventh, because seven times the original coefficient divided by seven leaves one; the reciprocal term becomes -2 $\ln|x|$. Add $C$. Differentiation returns 7x to the sixth - 2/$x$.

For ∫(3 $\sin x$ + 2 $\sec x$ $\tan x$) $dx$, use the negative-cosine result on the first term and the secant result on the second. The answer is -3 $\cos x$ + 2 $\sec x$ + $C$. Differentiation returns 3 $\sin x$ + 2 $\sec x$ $\tan x$.

For ∫($4^x$ - $5^x$) $dx$, use the base-specific denominator in each term. The result is $4^x$/$\ln4$ - $5^x$/$\ln5$ + $C$. The minus sign remains attached to the second term. If differentiating, $\ln4$ and $\ln5$ each cancel their corresponding denominator.

These examples reinforce a single dependable pattern: recognize, separate only by valid linearity, apply the exact formula, preserve signs, append one constant, and verify in the forward direction. The details vary from term to term, but the reasoning remains transparent.

### Choosing a useful representation

Two forms can describe the same integrand, and the simpler one often makes the correct formula obvious. A reciprocal power may be written with a negative exponent; a quotient over the variable may be split term by term; and a product of simple polynomial factors may be expanded. These rewrites are useful only when their algebra is exact. After rewriting, pause and identify every term again instead of carrying the first classification forward automatically.

For example, the expression $2x^2+3x+4+5/x$ contains three polynomial terms and a reciprocal term. The reciprocal is the one that produces a logarithm. If the denominator were $x$ but the numerator term were $5x$, that quotient would instead simplify to the constant 5 and integrate to $5x$. Looking at the simplified term, rather than at the fraction bar alone, determines the correct formula.

### Reading a final answer as a family

The symbol $C$ can take any fixed value. If $C=0$, the antiderivative is one particular function. If $C=8$, it is shifted upward by eight. Every such shift has the same derivative, so the complete answer includes all of them. A derivative check cannot determine which value of $C$ was present originally; the absence of that information is exactly why the constant remains arbitrary.

This interpretation also clarifies why an answer does not need several constants after a multi-term sum. If separate terms were given separate shifts, adding those shifts would produce one overall vertical displacement. The single symbol $C$ is therefore not a shortcut that loses answers; it represents the full collection of them.

### A sign ledger for trigonometric terms

When several trigonometric terms appear, write down the coefficient and the sign in the formula separately before multiplying. For a negative coefficient on sine, the coefficient is negative and the sine formula also contributes a negative, yielding a positive coefficient on cosine. For a positive coefficient on cosecant squared, the formula contributes a negative cotangent. For a negative coefficient on cosecant times cotangent, the two negatives yield positive cosecant.

This small ledger prevents the habit of matching only the function names. It is particularly helpful when the integrand already contains subtraction and the formula itself has a minus sign. After combining signs, differentiate each result to verify that the original sign has returned.

### Moving carefully between forms

The same term may be written in several ways, but its identity should remain clear. A reciprocal such as $1/x^3$ can be written as $x^{-3}$, which makes the power-rule exponent visible. A fraction whose numerator is a sum should be divided term by term when the denominator is a single power of the variable. A quotient such as $(x^2+5x+6)/(x+2)$ can be factored and simplified to $x+3$ wherever the denominator is nonzero. Each rewrite has a different purpose: the first clarifies an exponent, the second reveals separate terms, and the third removes a common factor.

Do not use the appearance of the original expression to decide the rule after it has been simplified. If a term reduces to a constant, integrate a constant. If division leaves $1/x$, use a logarithm. If cancellation creates a missing point, keep that point excluded. This order makes the algebra and integration fit together without changing what the function means.

### Checking the result when no formula seems obvious

If a term does not match one of the ten formula patterns, pause rather than guessing. Ask whether ordinary algebra can expand, divide, or simplify it into a sum of listed terms. If it can, show that rewrite and continue. If it cannot, the direct basic formulas do not supply a rule for it. This is a useful conclusion in its own right: a correct solution must use a rule that actually applies.

A quick check is to imagine differentiating the answer you are about to write. If you cannot explain why the derivative returns the original function, the pattern may not be valid. This question prevents errors such as treating a product as two separate integrals or moving a variable factor outside as though it were a fixed number.

### Using a derivative check to locate the first mistake

When the result does not differentiate back to the integrand, compare one term at a time rather than starting the whole solution over. If a power returns with the correct shape but the wrong numerical factor, the new exponent was likely not used as the divisor. If the returned exponent is wrong, the increase by one was misapplied. If the derivative of a logarithm is absent from the result, look for a reciprocal term that was sent through the ordinary power rule.

For an exponential, differentiate the proposed term and see whether the logarithm of the base cancels. For a trigonometric term, write the derivative of the proposed function, including its sign, beside the original term. This isolates whether the mistake came from the formula or from the coefficient already present in the integrand. A local correction preserves every term that was already right.

If the derivative matches a simplified expression but not the original one, return to the algebra. Multiply a quotient's simplified terms by its denominator to test the division; multiply cancelled factors back to test a factorization. This distinguishes a calculus error from an algebra error. It also explains why a final derivative check is powerful but should not replace checking a preceding rewrite.

A final answer has three separate parts of meaning: its derivative must match the integrand, its constant must represent all possible vertical shifts, and its domain must respect every point where the original expression is undefined. Checking these parts separately makes the reasoning both more reliable and easier to explain.