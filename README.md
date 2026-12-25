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
