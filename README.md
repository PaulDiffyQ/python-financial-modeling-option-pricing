# Python Financial Modeling — Option Pricing (Black-Scholes & Monte Carlo)

## Overview

This project demonstrates a production-style financial modeling workflow in Python using Jupyter Notebook. The model prices European call and put options using both the Black-Scholes analytical framework and a Monte Carlo simulation approach.

The objective is to show how traditional financial modeling techniques—often built in Excel—can be translated into scalable, transparent Python-based models.

## Example Output

![Monte Carlo Distribution of Discounted Call Payoffs](images/call_payoff_distribution.png)

## Key Features

- Black-Scholes option pricing for European calls and puts
- Calculation of option Greeks (Delta, Gamma, Theta, Vega, Rho)
- Monte Carlo simulation for option valuation
- Sensitivity analysis across volatility, strike price, and time to maturity
- Visualization of results using Matplotlib

## Repository Structure

- `notebooks/` - interactive modeling and analysis
- `src/` - core pricing logic and reusable functions
- `images/` - output charts and visuals

## Modeling Approach

The notebook is structured to reflect a real-world financial modeling workflow:

1. Define model inputs and assumptions
2. Implement core pricing functions
3. Calculate sensitivities (Greeks)
4. Perform scenario and sensitivity analysis
5. Run Monte Carlo simulations
6. Visualize outputs and interpret results

## Business Context

While option pricing is often viewed as a quantitative finance exercise, the structure of this model aligns closely with FP&A and financial modeling practices:

- Clear separation of inputs, assumptions, and outputs
- Scenario-driven analysis
- Sensitivity testing of key drivers
- Transparent, reproducible calculations

This approach mirrors how complex Excel-based models can be translated into Python to improve scalability, auditability, and automation.

## Technologies Used

- Python (NumPy, Pandas, SciPy)
- Jupyter Notebook
- Matplotlib

## Author

Paul Cox
- 20+ years in analytics, FP&A, and financial modeling
- Certificate in Quantitative Finance (CQF)
- Experience building and automating complex financial models across SQL, BI platforms, and Excel

## Next Steps

Planned enhancements:

- Implied volatility calculation
- Binomial tree option pricing model
- Additional scenario analysis and percentile-based fan charts
- Extension of the Monte Carlo framework for more advanced simulation use cases

---

This project is part of an ongoing effort to formalize financial modeling workflows in Python and bridge traditional FP&A modeling with modern data and analytics tooling.
