# COM4043 Week 4 Lab 2 Answers

## Part I — Functions

### Task I-1: Domains and ranges

| Function | Domain | Range |
| --- | --- | --- |
| \(g(t) = 3t^2 + 2t + 1\) | \([-2, 2]\) | \([2/3, 17]\) |
| \(h(x) = -2x + 2\) | \([-5, 10]\) | \([-18, 12]\) |

For \(g(t)\), the turning point is at \(t=-1/3\), where \(g(t)=2/3\).
The largest endpoint value is \(g(2)=17\). For \(h(x)\), the function is
decreasing, so its endpoint values determine the range.

### Task I-2: Additional graphs

The six requested functions are implemented by
[com4043_week_4_lab2.py](com4043_week_4_lab2.py):

1. \(f(x)=3x^3+2x+1\), \(-10\leq x\leq10\)
2. \(f(x)=x^4-4x^2\), \(-5\leq x\leq5\)
3. \(f(x)=2\sin(3x)\), \(-\pi\leq x\leq\pi\)
4. \(f(x)=e^{-x^2/2}\), \(-5\leq x\leq5\)
5. \(f(x)=e^{-0.2x}\sin(3x)\), \(0\leq x\leq20\)
6. \(f(x)=x\sin(x)\), \(-4\pi\leq x\leq4\pi\)

Run option 2 to save the six graphs in `week4_lab2_plots`.

## Part II — Mathematical Modelling

### Task 1: Café pricing — profit maximisation

Let \(p\) be the price of one coffee in pounds. The sales model is:

\[
q(p)=100-20(p-3)=160-20p
\]

The daily revenue is \(R(p)=p(160-20p)\). The daily cost is:

\[
C(p)=80+q(p)=240-20p
\]

Therefore, daily profit is:

\[
P(p)=R(p)-C(p)=-20p^2+180p-240
\]

This is a downward-opening quadratic. Its vertex occurs at:

\[
p=\frac{-180}{2(-20)}=4.5
\]

At £4.50 per cup, the café sells 70 cups and makes a maximum daily profit of
£165.00. Option 3 of the Python program plots this result.

### Task 2: Driving speed and fuel consumption

The model supplied by the worksheet is:

\[
f(v)=12+0.0015(v-60)^2,\qquad 40\leq v\leq70
\]

Here, \(v\) is the average speed in mph and \(f(v)\) is fuel consumption in
litres per 100 miles. The constant 12 is the minimum baseline consumption in
this model, reached at \(v=60\).

| Speed (mph) | Fuel consumption (L/100 miles) |
| ---: | ---: |
| 50 | 12.150 |
| 55 | 12.0375 |
| 60 | 12.000 |
| 65 | 12.0375 |
| 70 | 12.150 |

Since \((v-60)^2\geq0\), \(f(v)\) is minimised when \(v=60\). The 120-mile
journey would use \(12\times120/100=14.4\) litres at that speed.

Limitations include:

- Real fuel consumption also depends on traffic, hills, wind, vehicle load,
  tyre pressure, acceleration, and vehicle design.
- The model is symmetric around 60 mph and may not reflect the actual
  relationship between speed and fuel consumption.
- It ignores journey time, speed limits, safety, road conditions, and traffic
  congestion.

The model could be improved by collecting real vehicle data across different
speeds and fitting a model that also includes load, road type, weather, and
traffic conditions.

### Task 3: Homemade lunch or purchased lunch

The five modelling steps are:

1. **Define the problem:** choose the cheaper option for \(d\) lunches per
   week.
2. **Make assumptions:** a £25 grocery shop provides up to 10 homemade
   lunches across two weeks. A purchased lunch costs £4. The grocery shop is
   treated as a fixed upfront cost for the first 10 lunches.
3. **Build the model:**
   \[
   H(d)=25,\qquad B(d)=4d,\qquad 0<d\leq10
   \]
4. **Solve and interpret:** set the costs equal:
   \(25=4d\), so \(d=6.25\) lunches. Since lunches are whole units, buying
   lunch is cheaper through lunch 6, while the homemade option becomes
   cheaper from lunch 7. At 7 lunches, homemade food costs £25 compared with
   £28 when buying lunch.
5. **Evaluate the model:** the result changes if ingredient prices, preparation
   time, waste, portion sizes, or the café price changes. A better model would
   include the monetary value of preparation time and varying meal costs.

For example, at five lunches per week:

\[
H(5)=£25.00,\qquad B(5)=£20.00
\]

The corresponding calculation is available as option 5 in the Python program.
