# Data Analytics Projects

Production-ready data analytics projects showcasing statistical analysis, time-series forecasting, and business intelligence.

## 📋 Project Overview

| Project | Focus | Key Skills | Technologies |
|---------|-------|-----------|--------------|
| **A/B Testing** | E-Commerce Experimentation | Statistics, Hypothesis Testing, Power Analysis | Python, SciPy, Streamlit |
| **Forecasting** | Demand Forecasting & Inventory | Time-Series Analysis, Optimization | ARIMA, SQL, Plotly |

---

## 🎯 E-Commerce A/B Testing Dashboard

**Data**: E-commerce A/B test data (50K records)

### What You'll Build
- Statistical hypothesis testing (Chi-square, Welch's t-test)
- Confidence interval calculations (Wilson score method)
- Power analysis and sample size calculator
- Interactive Streamlit dashboard
- Comprehensive error handling and logging

### Key Analyses
- ✅ Conversion rate analysis with significance testing
- ✅ Revenue impact (uplift calculation, effect sizes)
- ✅ Sample size planning for desired power

### Error Handling
- Data validation (nulls, types, ranges)
- Statistical assumptions checking
- File I/O error recovery
- Automated error reports

### Run It
```bash
cd project_1_ab_testing
pip install -r requirements.txt
streamlit run app.py
```

### Business Value
Provides A/B testing framework ready to handle e-commerce experiments at scale.

---

## 📊 Sales Forecasting & Inventory Optimization

**Data**: Multi-product time-series sales data (24 months, 5 products)

### What You'll Build
- ARIMA time-series forecasting with configurable orders
- Inventory optimization (safety stock, reorder points, EOQ)
- Forecast accuracy evaluation (RMSE, MAE, MAPE)
- Multi-product dashboard
- Error tracking for data quality

### Key Analyses
- ✅ 30-day demand forecasting with 95% confidence intervals
- ✅ Optimal inventory levels per product
- ✅ AIC/BIC model comparison
- ✅ Reorder point and economic order quantity calculations

### Error Handling
- Data sufficiency checks
- Model convergence validation
- Inventory constraint validation
- File handling with recovery

### Run It
```bash
cd project_2_forecasting
pip install -r requirements.txt
streamlit run app.py
```

### Business Value
Reduces stockouts and excess inventory through data-driven forecasting.

---

## 🏗️ Project Structure (Uniform Across All)

```
project_X_*/
├── src/                    # Core analysis modules
│   ├── error_handler.py    # Error logging and analysis
│   ├── data_generator.py   # Data generation + validation
│   ├── *_analysis.py       # Main analysis logic
│   └── main.py             # Pipeline orchestration
├── app.py                  # Streamlit dashboard
├── data/                   # Synthetic data (CSV)
│   └── *.csv
├── reports/                # Error logs & analysis
│   └── error_analysis.json
├── sql/                    # Database schemas
│   └── schema.sql
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

---

## 🛡️ Error Handling Architecture

### Across All Projects
Every project includes:

1. **Comprehensive Logging**
   - Structured error capture with timestamps
   - Error categorization (DataQuality, FileIO, Analysis, etc.)
   - Automatic error report generation

2. **Data Validation**
   - Null value checking
   - Type validation
   - Range checking
   - Dimensionality verification

3. **Error Recovery**
   - Graceful failure modes
   - Informative error messages
   - Suggested fixes in logs

4. **Error Analysis**
   - JSON error reports
   - Error counts by type
   - Severity classification
   - Traceback capture

### Error Report Example
```json
{
  "total_errors": 0,
  "total_warnings": 2,
  "errors_by_type": {},
  "errors_by_severity": {"WARNING": 2},
  "timestamp": "2024-11-29T15:30:00"
}
```

---

## 📊 Skills Showcase by Project

### A/B Testing & Statistics
- Hypothesis testing (Chi-square, t-tests)
- Confidence intervals (Wilson score)
- Power analysis and effect sizing
- Statistical significance testing

### Time-Series & Forecasting
- ARIMA modeling
- Trend and seasonality extraction
- Inventory optimization
- Demand forecasting
- Model comparison (AIC/BIC)


---

## 🚀 Setup & Usage

### 1. Install Dependencies
```bash
pip install -r project_1_ab_testing/requirements.txt
pip install -r project_2_forecasting/requirements.txt
```

### 2. Run Projects
```bash
# A/B Testing Dashboard
cd project_1_ab_testing
streamlit run app.py

# Forecasting & Inventory Optimization
cd project_2_forecasting
streamlit run app.py
```

### 3. Generate Error Reports
Error reports are automatically generated in `{project}/reports/error_analysis.json`

---

## 📈 Key Metrics

### A/B Testing
- Chi-square test p-values with significance thresholds
- Conversion uplift quantification with confidence intervals
- Statistical power analysis and sample sizing

### Forecasting
- Forecast accuracy (RMSE, MAPE, MAE)
- 30-day demand predictions with confidence bands
- Inventory optimization recommendations

---

## 🔧 Production Deployment Notes

### Database Integration
Each project has SQL schemas ready for PostgreSQL/Redshift:
- Fact and dimension tables
- Indexes for query optimization
- Primary and foreign key constraints

### Real-Time Updates
Data generation scripts support simulating real-time updates:
- A/B Testing: New conversion events and test results
- Forecasting: Daily sales transactions and inventory levels

### Error Handling in Production
- Structured logging to log aggregation (ELK, CloudWatch)
- Alert thresholds for critical errors
- Error reports for compliance and debugging

---

## 📝 Technical Details

### Code Quality
- ✅ Type hints throughout
- ✅ Docstrings for all functions
- ✅ Error handling at module boundaries
- ✅ Logging best practices
- ✅ DRY principle followed
- ✅ Modular design for reusability

### Testing Ready
- Input validation in all functions
- Edge case handling (empty data, nulls, negative values)
- Comprehensive error messages
- Automated error reporting

### Scalability
- Stateless design allows horizontal scaling
- Efficient pandas operations
- Proper indexing for large datasets
- Caching in Streamlit dashboards

---

## 📞 Support & Troubleshooting

### Common Issues

**Issue**: "No module named 'src'"
```bash
# Solution: Run from project directory
cd project_1_ab_testing
streamlit run app.py
```

**Issue**: "Insufficient data for analysis"
```bash
# Solution: Generated data is in data/*.csv
# Ensure data files exist before running analysis
```

**Issue**: "Model convergence failed"
```bash
# Solution: Check error_analysis.json in reports/
# Adjust data size or ARIMA parameters
```

---

## 🎯 Planned Enhancements

### Data Integration
- PostgreSQL/Redshift database integration
- Real-time streaming data pipelines
- Data quality monitoring and alerting

### Model Improvements
- Bayesian methods for A/B testing
- Advanced time-series models (Prophet, neural networks)
- Ensemble and stacking methods

### Production Deployment
- FastAPI/Flask REST API endpoints
- Containerization with Docker
- CI/CD pipeline automation
- Monitoring and observability setup

---

## 📄 Attribution

All projects include comprehensive error handling and production-ready code.

**Created**: 2026  
**Author**: Ayesha Siddiqua
