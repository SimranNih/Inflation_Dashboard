# Inflation_Dashboard

A Python and Excel-based macro research tool designed to identify potential relative value opportunities across inflation-linked bonds (ILBs), nominal government bonds, and Zero-Coupon Inflation Swaps (ZCIS).
The framework combines market-implied inflation measures with macroeconomic indicators to generate structured inflation trade signals.

Key Features
Breakeven Inflation (BEI) Analysis
ZCIS vs BEI Relative Value Assessment
ZCIS vs ILB Yield Comparison
Macro Confirmation Framework
Rule-Based Trade Signal Generation
Multi-Country Coverage

Market Inputs
      ↓
Breakeven Inflation Analysis
      ↓
ZCIS vs ILB Relative Value Analysis
      ↓
Macro Confirmation Layer
      ↓
Trade Signal Generation

Python Modules
| Script                     | Function                                                  |
| -------------------------- | --------------------------------------------------------- |
| breakeven_calc.py          | Calculates breakeven inflation and relative value signals |
| zcis_vs_ilb_tracker.py     | Evaluates ZCIS vs ILB spreads                             |
| trade_signal_with_macro.py | Applies macro scoring and confirms trade signals          |

Methodology

The framework compares inflation expectations embedded in:

Government Bonds
Inflation-Linked Bonds
Inflation Swaps

Market pricing signals are then evaluated against macroeconomic conditions such as:

Real Policy Rates
Core Inflation
Energy Price Momentum
CPI Surprises

The objective is to distinguish between market pricing and underlying inflation fundamentals.

**Future Enhancements**
Fiscal Policy Overlay
Growth & Recession Indicators
Inflation Dispersion Analysis
Commodity Inflation Models
Bloomberg API Integration

**Technologies**
Python
Pandas
OpenPyXL
Microsoft Excel

****Disclaimer For research and educational purposes only****

