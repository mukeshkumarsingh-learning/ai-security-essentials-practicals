# P07 - Single points of failure
**About 25 minutes | Related episodes: 17, 18 | No code, accounts or hardware needed.**

All data are synthetic and invented by a script. They are not observations of any real system, business or person. These exercises teach reasoning with numbers; they are not tests, benchmarks, assessments or advice. Do not use the outputs to configure or approve a real system.

data.csv lists which invented component of a small support system depends on which other. 'support_inbox, email_gateway' means the inbox relies on the gateway.

1. For each component count how many components rely on it directly, and the total number of other components affected if it fails, directly or through a chain (do not count the component itself).
2. Which component would hurt most if it failed? Which two components share a supplier risk that a single contract could create?
3. Name one safeguard that reduces the damage if the top component fails, and one thing you would ask its supplier.
4. What does this list not show (think: which dependencies are missing from the file)?
