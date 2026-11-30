# Project 1: E-Commerce A/B Testing Dashboard

## Overview
Production-grade A/B testing platform for e-commerce conversion rate and revenue optimization with comprehensive error handling.

## Skills Demonstrated
- **Statistics**: Chi-square tests, Welch's t-tests, Wilson confidence intervals, power analysis
- **Python**: pandas, NumPy, SciPy, error handling, logging
- **Data Engineering**: Data generation, validation, pipeline orchestration
- **Visualization**: Streamlit, Plotly interactive dashboards
- **Error Analysis**: Comprehensive logging, error tracking, automated reporting

## Key Features
✅ Statistical hypothesis testing (conversion rates, revenue)
✅ Confidence intervals with Wilson score method
✅ Sample size / power calculator
✅ Revenue impact analysis (effect size calculation)
✅ Comprehensive error handling with categorization
✅ Automated error analysis reports
✅ Interactive Streamlit dashboard

## Project Structure
```
project_1_ab_testing/
├── src/
│   ├── error_handler.py      # Error logging and analysis
│   ├── data_generator.py     # Synthetic data generation with validation
│   ├── ab_analysis.py        # Statistical tests and analysis
│   └── main.py               # Pipeline orchestration
├── app.py                    # Streamlit dashboard
├── data/
│   └── ab_test_data.csv     # Generated synthetic data
├── reports/
│   └── error_analysis.json  # Error logs and reports
├── sql/
│   └── schema.sql           # Database schema
└── requirements.txt

```

## Running the Project

### Setup
```bash
pip install -r requirements.txt
```

### Generate Data & Run Analysis
```bash
python -m src.main
```

### Launch Dashboard
```bash
streamlit run app.py
```

## Error Handling Features

### Error Categories
1. **Data Quality Errors**: Null values, invalid types, out-of-range values
2. **Data Generation Errors**: Invalid parameters, inconsistent data
3. **Statistical Analysis Errors**: Insufficient data, invalid inputs
4. **File I/O Errors**: Missing files, permission issues
5. **Validation Errors**: Type mismatches, constraint violations

### Error Tracking
- All errors logged with timestamp, type, message, and context
- Automatic error report generation (error_analysis.json)
- Error categorization by type and severity
- Full traceback captured for debugging

## Key Analyses

### 1. Conversion Rate Analysis
- Chi-square test of independence
- 95% Wilson confidence intervals
- Uplift calculation with significance testing

### 2. Revenue Analysis
- Welch's t-test (unequal variances)
- Effect size (Cohen's d) calculation
- Box plots with distribution comparison

### 3. Power Analysis
- Sample size calculator for desired effect size
- Based on effect size (Cohen's h) for proportions
- Customizable alpha and power levels

## Results Interpretation

### Significant Result Example
```
Control CR: 8.00%, Treatment CR: 12.00%
Uplift: +50.0% | p-value: 0.0001 | ✅ Significant
```

### Non-Significant Result Example
```
Control CR: 8.00%, Treatment CR: 8.50%
Uplift: +6.25% | p-value: 0.2847 | ❌ Not Significant
```

## Data Schema (SQL)

```sql
CREATE TABLE ab_test_events (
    event_id SERIAL PRIMARY KEY,
    user_id INT NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    variant VARCHAR(20) CHECK (variant IN ('control', 'treatment')),
    converted BOOLEAN,
    revenue DECIMAL(10, 2),
    session_duration INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_variant ON ab_test_events(variant);
CREATE INDEX idx_timestamp ON ab_test_events(timestamp);
CREATE INDEX idx_user ON ab_test_events(user_id);
```

## Error Analysis Report Example
```json
{
  "total_errors": 0,
  "total_warnings": 2,
  "errors_by_type": {},
  "errors_by_severity": {"WARNING": 2},
  "timestamp": "2024-11-29T15:30:00"
}
```

## Deployment Notes
- Stateless design allows horizontal scaling
- Error logs archived daily for compliance
- Dashboard caches calculations for performance
- Production deployment: Use environment variables for database credentials

## Next Steps for Production
- [ ] Connect to production database instead of CSV
- [ ] Add real-time data streaming (Kafka)
- [ ] Implement automated alerting on significant results
- [ ] Add multi-variant testing support
- [ ] Implement sequential testing (mSPRT)
- [ ] Add cohort analysis and segmentation
