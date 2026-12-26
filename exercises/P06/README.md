# P06 - How much evidence is enough?
**About 20 minutes | Related episodes: 35 | No code, accounts or hardware needed.**

All data are synthetic and invented by a script. They are not observations of any real system, business or person. These exercises teach reasoning with numbers; they are not tests, benchmarks, assessments or advice. Do not use the outputs to configure or approve a real system.

data.csv shows two invented test runs of the same tool. Both found a 5% error rate.

1. Compute each error rate. Work out a 95% interval for each rate with the Wilson formula (use the same method in P08). With p = k/n and z = 1.96: centre = (p + z*z/(2n)) / (1 + z*z/n); half-width = z * sqrt(p(1-p)/n + z*z/(4n*n)) / (1 + z*z/n); the interval is centre minus half-width to centre plus half-width. In a spreadsheet put k in B2, n in C2, then p = B2/C2, centre = (p+1.96^2/(2*C2))/(1+1.96^2/C2), and so on. The shortcut p plus or minus 2 x sqrt(p(1-p)/n) is only a rough check and can go below zero for small samples.
2. Which result would you rely on to say 'errors are under 10%'? Why?
3. Write one sentence you can safely say from Team A's run and one you cannot.
4. What does neither run tell you about where the errors fall?
