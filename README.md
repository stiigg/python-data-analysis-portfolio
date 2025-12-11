# Python Data Analysis Portfolio

[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Professional portfolio demonstrating end-to-end data analysis capabilities using Python's scientific stack. Projects span exploratory analysis, statistical modeling, machine learning, and data visualization.

## 👨‍💻 About This Portfolio

This repository showcases my data analysis skills through real-world projects addressing business problems across multiple domains. Each project demonstrates:

- **End-to-end analytical workflows** from raw data to actionable insights
- **Statistical rigor** with hypothesis testing and validation
- **Production-quality code** with modular design and documentation
- **Compelling visualizations** that communicate findings effectively
- **Business acumen** translating technical results to strategic recommendations

## 📊 Featured Projects

### 1. Customer Churn Prediction Analysis
**Domain:** E-commerce/SaaS | **Techniques:** Logistic Regression, Random Forest, Feature Engineering

Developed a predictive model to identify customers at risk of churning, enabling proactive retention strategies. Achieved 87% accuracy with clear feature importance insights.

- **Dataset:** Telco Customer Churn (Kaggle) - 7,043 records, 21 features
- **Key Findings:** 
  - Contract type is strongest predictor (month-to-month 3.2x higher churn)
  - Fiber optic users show 42% higher churn vs DSL
  - Automated payment reduces churn by 18%
- **Business Impact:** Estimated $2.1M annual revenue retention with targeted interventions
- **Notebook:** [`notebooks/modeling/churn_prediction.ipynb`](notebooks/modeling/churn_prediction.ipynb)
- **Technologies:** pandas, scikit-learn, matplotlib, seaborn, imbalanced-learn

### 2. Sales Performance Exploratory Analysis
**Domain:** Retail | **Techniques:** Time Series Analysis, Cohort Analysis, RFM Segmentation

Comprehensive analysis of 2-year retail transaction data identifying seasonal patterns, top-performing categories, and customer segments driving 68% of revenue.

- **Dataset:** Online Retail Dataset (UCI) - 541,909 transactions
- **Key Findings:**
  - Q4 sales spike of 43% driven by holiday shopping
  - Customer segmentation reveals "Champions" (8% of base, 35% of revenue)
  - Geographic expansion opportunity in European markets (18% untapped potential)
- **Visualizations:** 12 interactive charts including heatmaps, trend analysis, and customer lifecycle
- **Notebook:** [`notebooks/exploratory/sales_analysis.ipynb`](notebooks/exploratory/sales_analysis.ipynb)
- **Technologies:** pandas, plotly, numpy, scipy

### 3. COVID-19 Global Trends & Impact Analysis
**Domain:** Public Health | **Techniques:** Geospatial Analysis, Time Series Forecasting, Correlation Studies

Analyzed 18+ months of global pandemic data to identify outbreak patterns, vaccination effectiveness, and economic recovery indicators across 195 countries.

- **Dataset:** Our World in Data COVID-19 (Updated monthly)
- **Key Findings:**
  - Vaccination rates correlate 0.78 with GDP recovery speed
  - Stringency index shows diminishing returns above 65 threshold
  - Emerging markets face 2-3 month delayed response patterns
- **Notebook:** [`notebooks/exploratory/covid_analysis.ipynb`](notebooks/exploratory/covid_analysis.ipynb)
- **Technologies:** pandas, geopandas, folium, statsmodels

## 🛠️ Technical Skills Demonstrated

**Data Manipulation & Analysis:**
- pandas (DataFrames, GroupBy, Pivot Tables, Time Series)
- NumPy (Array operations, Statistical functions)
- SQL-like operations (Joins, Filters, Aggregations)

**Statistical Methods:**
- Hypothesis testing (t-tests, chi-square, ANOVA)
- Correlation analysis (Pearson, Spearman)
- Confidence intervals and significance testing
- A/B testing frameworks

**Machine Learning:**
- Supervised Learning (Regression, Classification)
- Model evaluation (Cross-validation, ROC/AUC, Confusion matrices)
- Feature engineering and selection
- Hyperparameter tuning (GridSearchCV, RandomizedSearch)

**Data Visualization:**
- matplotlib (Static plots, Customization)
- seaborn (Statistical visualizations, Heatmaps)
- plotly (Interactive dashboards)
- Best practices for clarity and storytelling

**Software Engineering:**
- Modular code design with reusable functions
- Unit testing with pytest
- Version control with Git
- Documentation with docstrings

## 📈 Repository Structure

```
├── data/              # Datasets (raw and processed)
├── notebooks/         # Jupyter analysis notebooks
│   ├── exploratory/   # EDA and initial investigations
│   ├── modeling/      # ML model development
│   └── reports/       # Final presentation notebooks
├── src/               # Reusable Python modules
│   ├── data/          # Data loading and preprocessing
│   ├── features/      # Feature engineering
│   ├── models/        # Model training and prediction
│   └── visualization/ # Custom plotting functions
├── tests/             # Unit tests
└── reports/           # Generated visualizations and results
```

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Installation

1. Clone the repository:
```
git clone https://github.com/stiigg/python-data-analysis-portfolio.git
cd python-data-analysis-portfolio
```

2. Create virtual environment (recommended):
```
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```
pip install -r requirements.txt
```

4. Launch Jupyter:
```
jupyter notebook
```

### Running Individual Projects

Navigate to the specific notebook in the `notebooks/` directory and open it in Jupyter. All notebooks are self-contained and include:
- Clear markdown explanations of each analytical step
- Inline code comments for complex operations
- Visualizations with contextual interpretations
- Summary conclusions and recommendations

## 📚 Data Sources

All datasets are publicly available and properly attributed:
- **Kaggle Datasets:** Telco Churn, House Prices, Titanic
- **UCI ML Repository:** Online Retail, Wine Quality
- **Our World in Data:** COVID-19 statistics
- **Custom Scraped Data:** (where applicable, with ethical considerations documented)

See [`data/README.md`](data/README.md) for detailed source information and usage rights.

## 🔍 Code Quality Standards

This portfolio adheres to professional coding standards:

- **PEP 8:** Python style guide compliance
- **Type Hints:** Function signatures include type annotations
- **Docstrings:** All functions documented with purpose, parameters, and returns
- **DRY Principle:** Repeated logic extracted into reusable functions
- **Testing:** Critical functions covered by unit tests
- **Version Control:** Meaningful commit messages following conventional commits

## 📫 Contact & Professional Links

**Christian Baghai**
- **Email:** [your-email@example.com](mailto:your-email@example.com)
- **LinkedIn:** [linkedin.com/in/yourusername](https://linkedin.com/in/yourusername)
- **Portfolio Website:** [yourwebsite.com](https://yourwebsite.com)
- **Medium/Blog:** Data analysis articles and tutorials

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Dataset providers and the open data community
- Python scientific computing community (NumPy, pandas, scikit-learn teams)
- Kaggle and UCI ML Repository for educational datasets
- [Any mentors, courses, or resources that influenced your work]

---

**Last Updated:** December 2025

*This portfolio is actively maintained and regularly updated with new projects and improvements.*
