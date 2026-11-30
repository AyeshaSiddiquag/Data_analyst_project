# Setup Guide: Portfolio Projects

## Quick Start (5 minutes)

### 1. Extract and Navigate
```bash
unzip portfolio_projects.zip
cd portfolio_projects
```

### 2. Install Dependencies
```bash
# Install all project dependencies
pip install -r project_1_ab_testing/requirements.txt
pip install -r project_2_forecasting/requirements.txt
pip install -r project_3_churn/requirements.txt
```

### 3. Run Projects
```bash
# Terminal 1: Project 1
cd project_1_ab_testing
streamlit run app.py

# Terminal 2: Project 2
cd project_2_forecasting
streamlit run app.py

# Terminal 3: Project 3
cd project_3_churn
streamlit run app.py
```

Dashboards will open at:
- http://localhost:8501 (Project 1)
- http://localhost:8502 (Project 2)
- http://localhost:8503 (Project 3)

---

## Detailed Setup

### Prerequisites
- Python 3.8+
- pip
- PostgreSQL (optional, for production setup)

### Environment Setup

#### Option A: Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### Option B: Conda
```bash
conda create -n portfolio_projects python=3.10
conda activate portfolio_projects
```

### Installation

#### Full Installation
```bash
cd portfolio_projects

# Install all requirements
pip install -r project_1_ab_testing/requirements.txt
pip install -r project_2_forecasting/requirements.txt
pip install -r project_3_churn/requirements.txt
```

#### Individual Project Installation
```bash
# Just Project 1
pip install -r project_1_ab_testing/requirements.txt

# Just Project 2
pip install -r project_2_forecasting/requirements.txt

# Just Project 3
pip install -r project_3_churn/requirements.txt
```

---

## Running Each Project

### Project 1: A/B Testing Dashboard

```bash
cd project_1_ab_testing

# Generate data and run analysis
python -m src.main

# Launch interactive dashboard
streamlit run app.py
```

**What happens:**
1. Data generation: 50,000 synthetic A/B test events
2. Analysis: Chi-square test, t-test, power analysis
3. Dashboard: Interactive visualizations with Plotly
4. Reports: Error analysis saved to `reports/error_analysis.json`

**Output files:**
- `data/ab_test_data.csv`: Generated test data
- `reports/error_analysis.json`: Error log
- Streamlit dashboard at http://localhost:8501

### Project 2: Sales Forecasting Dashboard

```bash
cd project_2_forecasting

# Launch interactive dashboard (auto-generates data)
streamlit run app.py
```

**What happens:**
1. Data generation: 2 years of sales data for 5 products
2. Analysis: ARIMA forecasting, inventory optimization
3. Dashboard: Forecasts with confidence intervals
4. Reports: Error logs

**Output files:**
- `data/sales_data.csv`: Generated sales data
- Streamlit dashboard at http://localhost:8502

### Project 3: Customer Churn Dashboard

```bash
cd project_3_churn

# Launch interactive dashboard (auto-generates data)
streamlit run app.py
```

**What happens:**
1. Data generation: 5,000 customer records with churn
2. Analysis: RFM segmentation, ML models
3. Dashboard: Customer segments, churn predictions
4. Reports: Error logs

**Output files:**
- `data/customer_data.csv`: Generated customer data
- Streamlit dashboard at http://localhost:8503

---

## Project Structure

```
portfolio_projects/
├── README.md                      # Main overview
├── SETUP_GUIDE.md                # This file
├── SQL_SCHEMAS.sql               # All database schemas
│
├── project_1_ab_testing/
│   ├── src/
│   │   ├── error_handler.py      # Error logging system
│   │   ├── data_generator.py     # Data generation
│   │   ├── ab_analysis.py        # Statistical analysis
│   │   └── main.py               # Pipeline runner
│   ├── app.py                    # Streamlit dashboard
│   ├── data/                     # Generated data
│   ├── reports/                  # Error reports
│   ├── requirements.txt
│   └── README.md
│
├── project_2_forecasting/
│   ├── src/
│   │   ├── forecast_data_gen.py  # Data generation
│   │   ├── forecast_analysis.py  # ARIMA & inventory
│   │   └── ...
│   ├── app.py
│   ├── data/
│   ├── reports/
│   ├── requirements.txt
│   └── README.md
│
└── project_3_churn/
    ├── src/
    │   ├── churn_data_gen.py     # Data generation
    │   ├── churn_analysis.py     # ML & segmentation
    │   └── ...
    ├── app.py
    ├── data/
    ├── reports/
    ├── requirements.txt
    └── README.md
```

---

## Understanding Error Handling

Each project tracks errors automatically:

### Error Report Location
```
{project}/reports/error_analysis.json
```

### Error Report Contents
```json
{
  "total_errors": 0,
  "total_warnings": 2,
  "errors_by_type": {
    "DataSize": 1
  },
  "errors_by_severity": {
    "WARNING": 2
  },
  "detailed_errors": [
    {
      "timestamp": "2024-11-29T15:30:00",
      "error_type": "DataSize",
      "message": "Large dataset requested",
      "severity": "WARNING",
      "context": {"n_records": 50000}
    }
  ]
}
```

### Error Types by Project

**Project 1 (A/B Testing):**
- DataGeneration: Invalid parameters
- DataQuality: Null values, outliers
- Validation: Type mismatches
- Statistical: Insufficient data

**Project 2 (Forecasting):**
- DataGeneration: Invalid time ranges
- Forecasting: Model convergence issues
- Inventory: Invalid parameters
- FileIO: Data save/load errors

**Project 3 (Churn):**
- DataGeneration: Invalid parameters
- RFMAnalysis: Missing columns
- Segmentation: Invalid grouping
- Modeling: Training failures

---

## Customization

### Adjust Data Size

**Project 1 (A/B Testing):**
```python
# In src/main.py
df = generator.generate_ab_test_data(n_records=100000)  # Default: 50,000
```

**Project 2 (Forecasting):**
```python
# In app.py
df = gen.generate_sales_data(n_months=24, n_products=10)  # Default: 5 products
```

**Project 3 (Churn):**
```python
# In app.py
df = gen.generate_customer_data(n_customers=10000)  # Default: 2,000
```

### Adjust Analysis Parameters

**Project 1:**
```python
# In app.py sidebar
alpha = 0.05  # Significance level
power = 0.8   # Statistical power
```

**Project 2:**
```python
# In app.py sidebar
arima_order = (1, 1, 1)  # (p, d, q) parameters
forecast_periods = 30   # Days to forecast
```

**Project 3:**
```python
# In app.py sidebar
safety_stock_factor = 1.5  # Inventory buffer
```

---

## Production Deployment

### Database Setup

#### Create Tables (PostgreSQL)
```bash
psql -U postgres -d your_database -f SQL_SCHEMAS.sql
```

#### Update Connection Strings
```python
# In each project's config
DATABASE_URL = "postgresql://user:password@localhost:5432/portfolio_db"
```

### Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY project_1_ab_testing/ ./project_1_ab_testing/
COPY requirements.txt .

RUN pip install -r requirements.txt

CMD ["streamlit", "run", "project_1_ab_testing/app.py"]
```

Build and run:
```bash
docker build -t portfolio-projects .
docker run -p 8501:8501 portfolio-projects
```

---

## Troubleshooting

### Issue: "No module named 'src'"
**Solution:** Run from project directory
```bash
cd project_1_ab_testing
python -m src.main
```

### Issue: "Streamlit not found"
**Solution:** Install Streamlit
```bash
pip install streamlit==1.29.0
```

### Issue: "Data file not found"
**Solution:** Ensure data is generated first
```bash
python -m src.main  # This generates data
streamlit run app.py  # This reads generated data
```

### Issue: "Port 8501 already in use"
**Solution:** Use different port
```bash
streamlit run app.py --server.port=8505
```

### Issue: Memory error with large datasets
**Solution:** Reduce data size
```python
df = generator.generate_ab_test_data(n_records=10000)  # Reduce from 50,000
```

---

## Development

### Adding New Features

1. **Add new analysis module** in `src/`
```python
# src/new_analysis.py
class NewAnalyzer:
    def __init__(self, error_analyzer):
        self.error_analyzer = error_analyzer
```

2. **Import in app.py**
```python
from src.new_analysis import NewAnalyzer
```

3. **Add to dashboard**
```python
with tab_new:
    analyzer = NewAnalyzer(error_analyzer)
    results = analyzer.analyze()
    st.plotly_chart(results.plot())
```

### Running Tests

Create `tests/test_analysis.py`:
```python
import unittest
from src.ab_analysis import ABTestAnalyzer

class TestABAnalysis(unittest.TestCase):
    def test_chi_square(self):
        # Test implementation
        pass

if __name__ == '__main__':
    unittest.main()
```

Run tests:
```bash
python -m pytest tests/
```

---

## Next Steps

1. **Week 1**: Run all projects locally, understand error handling
2. **Week 2**: Customize with your own data
3. **Week 3**: Deploy one project to cloud (Streamlit Cloud, Heroku, AWS)
4. **Week 4**: Build production database, integrate real data

---

## Support

### Error Reports
Check `{project}/reports/error_analysis.json` for detailed error information.

### Logs
Logs are printed to console and saved to files in `reports/`

### Documentation
Each project has detailed README.md with business context and technical details.

---

## Performance Benchmarks

| Project | Data Size | Load Time | Dashboard Response |
|---------|-----------|-----------|------------------|
| Project 1 | 50K rows | <5s | <1s |
| Project 2 | 24 months × 5 products | <3s | <1s |
| Project 3 | 5K customers | <2s | <1s |

---

**Ready to start? Run these commands:**

```bash
cd project_1_ab_testing
streamlit run app.py
```

**Good luck! 🚀**
