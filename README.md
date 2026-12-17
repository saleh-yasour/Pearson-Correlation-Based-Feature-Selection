# Pearson Correlation-Based Spectral Feature Selection
A Python implementation of Pearson correlation-based feature selection for spectral data and regression analysis.

# Overview
This repository provides a simple and configurable implementation of the Pearson Correlation method for selecting relevant spectral wavelengths.
The method calculates the Pearson correlation coefficient between each spectral feature and the response variable independently. Features are ranked according to the absolute correlation coefficient, allowing users to identify wavelengths with stronger linear relationships with the target variable.

# Features
- Pearson correlation coefficient calculation.
- Feature ranking based on absolute correlation.
- Top-K feature selection.
- Threshold-based feature selection.
- P-value calculation.
- Excel input and output support.
- Export of selected spectral features and corresponding response values.


# Requirements
Python 3.9 or later.
Install the required packages:
pip install pandas numpy scipy openpyxl

# Configuration
The following parameters can be modified in the Python script:

| Parameter | Description |
| `INPUT_FILE` | Input Excel file path |
| `SELECTION_MODE` | Feature selection strategy: `top_k` or `threshold` |
| `TOP_K` | Number of top-ranked features |
| `CORRELATION_THRESHOLD` | Minimum absolute correlation coefficient |
| `OUTPUT_FILE` | Output Excel file path |

# Feature Selection Strategies
1. Top-K Selection
Selects a predefined number of wavelengths with the highest absolute Pearson correlation coefficients.
2. Threshold-Based Selection**
Selects all wavelengths whose absolute Pearson correlation coefficients are greater than or equal to the specified threshold.
# Output
The script generates an Excel file containing three worksheets:
- `Feature_Ranking`: Ranked spectral features and their statistical results.
- `Selected_Features`: Selected wavelengths.
- `Selected_Data`: Sample identifiers, selected spectral features, and response variable.
# Statistical Considerations
Pearson correlation measures linear relationships and does not identify nonlinear dependencies or interactions between spectral wavelengths.
For unbiased model evaluation, feature selection must be performed exclusively within the training data of each validation split.
Nested Cross-Validation is recommended to prevent data leakage and obtain an unbiased estimate of model performance. Detailed nested validation procedures are outside the scope of this standalone implementation.
# Contribution
Contributions, suggestions, and bug reports are welcome.
If you identify an issue or have suggestions for improving the implementation, please open an issue or submit a pull request.
