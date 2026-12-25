# Portfolio stress analysis

## Visual analysis

![Scenario analysis](scenario-chart.svg)

Fictional 60/30/10 weights and scenario returns. See portfolio_risk.py for contributions and CSV inputs.

[Calculation code](portfolio_risk.py)


Compare weighted returns and asset contributions under supplied scenarios. Default holdings and returns are fictional.

## Run
Run python3 portfolio_risk.py. Optional CSV arguments are --positions positions.csv and --scenarios scenarios.csv. Positions use asset,weight and scenarios use scenario,asset,return. Values are decimal fractions.

## Interpretation
A 60/30/10 allocation with returns of -20%, +4% and +2% produces -10.6%. Contributions identify the source of loss. The model excludes fees, taxes, probabilities and path dependent losses.

## Research interpretation

**Working view.** A portfolio can lose money in a rate shock even when equity losses are smaller than in a selloff.

**Evidence and calculation.** The fictional 60/30/10 portfolio returns -10.6% in the selloff and -9.3% in the rate shock. In the latter, equities contribute -6.0 points and bonds -3.6 points.

**Counterargument.** These are imposed shocks without probabilities; changing correlations or liquidity can worsen realized losses.

**Decision and monitoring.** Review scenarios when exposures or duration change and test a joint equity and bond decline.
