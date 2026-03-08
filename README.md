# Bond Portfolio Risk Analyzer

This project analyzes the interest rate risk of bonds and bond portfolios using financial mathematics concepts such as duration, convexity, and yield curve pricing.

The model prices bonds, estimates price sensitivity to interest rate changes, and evaluates portfolio-level risk using Python.

## Model Features

The model includes:

- Bond pricing using discounted cash flows
- Yield curve pricing using spot interest rates
- Macaulay duration and modified duration
- Convexity calculation
- Duration-based price approximation
- Convexity-adjusted price approximation
- Interest rate sensitivity analysis
- Bond portfolio valuation
- Portfolio duration calculation
- Visualization of risk metrics

## Visual Outputs

The program generates the following visualizations:

1. Bond price vs interest rate  
2. Duration vs convexity approximation comparison  
3. Portfolio value sensitivity to interest rates  
4. Portfolio duration sensitivity to interest rates  

## Technologies Used

- Python
- NumPy
- Matplotlib

## Example Output
![Bond Price vs Interest Rate](bond_risk_output_01.png)
![Portfolio Value Sensitivity](bond_risk_output_02.png)
![Portfolio Duration Sensitivity](bond_risk_output_03.png)

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the analysis:

python bond_risk_analysis.py

## Purpose

This project demonstrates financial risk modeling techniques used in actuarial science, fixed-income analysis, and asset-liability management.