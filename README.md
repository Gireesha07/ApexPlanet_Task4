# ApexPlanet Task 4 – Data Storytelling & Statistical Validation

## Project Overview
This project focuses on validating business insights using statistical analysis and presenting the findings through a professional data storytelling presentation. An Independent Two-Sample T-Test was performed to determine whether customer gender has a significant impact on Total Sales.

## Objective
- Perform statistical hypothesis testing.
- Validate business assumptions using data.
- Present analytical findings in a business-friendly format.
- Demonstrate evidence-based decision-making.

## Tools & Technologies
- Python
- Pandas
- SciPy
- Microsoft PowerPoint
- Microsoft Word

## Dataset
**File:** `Cleaned_Sales_Dataset.csv`

## Statistical Test
- Test: Independent Two-Sample T-Test
- Null Hypothesis (H₀): No significant difference in Total Sales between Male and Female customers.
- Alternative Hypothesis (H₁): Significant difference in Total Sales between Male and Female customers.
- Significance Level (α): 0.05

## Results
- T-Statistic: **0.6820**
- P-Value: **0.4954**
- Decision: **Fail to Reject the Null Hypothesis**

## Business Conclusion
The statistical analysis indicates that customer gender does not significantly influence Total Sales. Future business decisions should focus on other factors such as product category, pricing, customer location, and purchasing behavior.

## Project Structure

ApexPlanet_Task4/
├── dataset/
│   └── Cleaned_Sales_Dataset.csv
├── docs/
│   ├── Statistical_Validation_Report.docx
│   └── Statistical_Validation_Report.pdf
├── images/
│   └── hypothesis_test_output.png
├── presentation/
│   └── Task4_Presentation.pptx
├── scripts/
│   └── hypothesis_testing.py
└── README.md

## Conclusion
This project demonstrates how statistical testing can validate business insights and support data-driven decision-making through clear storytelling and professional reporting.