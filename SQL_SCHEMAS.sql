-- ============================================================================
-- PORTFOLIO PROJECTS: SQL SCHEMAS FOR ALL 3 PROJECTS
-- ============================================================================

-- ============================================================================
-- PROJECT 1: A/B TESTING DATABASE
-- ============================================================================

-- Main A/B test events table
CREATE TABLE ab_test_events (
    event_id SERIAL PRIMARY KEY,
    user_id INT NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    variant VARCHAR(20) CHECK (variant IN ('control', 'treatment')),
    converted BOOLEAN NOT NULL DEFAULT FALSE,
    revenue DECIMAL(10, 2),
    session_duration INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX idx_ab_variant ON ab_test_events(variant);
CREATE INDEX idx_ab_timestamp ON ab_test_events(timestamp);
CREATE INDEX idx_ab_user ON ab_test_events(user_id);
CREATE INDEX idx_ab_converted ON ab_test_events(converted);

-- A/B test results summary (materialized view candidate)
CREATE TABLE ab_test_results (
    test_id SERIAL PRIMARY KEY,
    test_name VARCHAR(255) NOT NULL,
    variant VARCHAR(20),
    total_users INT,
    conversions INT,
    conversion_rate DECIMAL(5, 4),
    average_revenue DECIMAL(10, 2),
    test_start_date DATE,
    test_end_date DATE,
    p_value DECIMAL(10, 8),
    significant BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- PROJECT 2: SALES FORECASTING DATABASE
-- ============================================================================

-- Sales transactions (fact table)
CREATE TABLE sales_transactions (
    transaction_id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    product_id INT NOT NULL,
    quantity_sold INT NOT NULL,
    revenue DECIMAL(10, 2) NOT NULL,
    inventory INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Product dimension
CREATE TABLE dim_products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(255),
    category VARCHAR(100),
    supplier_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Inventory optimization results
CREATE TABLE inventory_levels (
    inventory_id SERIAL PRIMARY KEY,
    product_id INT NOT NULL,
    date DATE NOT NULL,
    average_demand DECIMAL(10, 2),
    std_demand DECIMAL(10, 2),
    safety_stock DECIMAL(10, 2),
    reorder_point DECIMAL(10, 2),
    economic_order_quantity DECIMAL(10, 2),
    current_inventory INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES dim_products(product_id)
);

-- Forecast table
CREATE TABLE sales_forecasts (
    forecast_id SERIAL PRIMARY KEY,
    product_id INT NOT NULL,
    forecast_date DATE NOT NULL,
    predicted_quantity DECIMAL(10, 2),
    lower_ci DECIMAL(10, 2),
    upper_ci DECIMAL(10, 2),
    actual_quantity DECIMAL(10, 2),
    forecast_error DECIMAL(10, 2),
    model_name VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES dim_products(product_id)
);

-- Indexes
CREATE INDEX idx_sales_date ON sales_transactions(date);
CREATE INDEX idx_sales_product ON sales_transactions(product_id);
CREATE INDEX idx_inventory_product ON inventory_levels(product_id);
CREATE INDEX idx_forecast_product_date ON sales_forecasts(product_id, forecast_date);

-- ============================================================================
-- PROJECT 3: CUSTOMER CHURN DATABASE
-- ============================================================================

-- Customer dimension
CREATE TABLE dim_customers (
    customer_id INT PRIMARY KEY,
    tenure_months DECIMAL(10, 2),
    monthly_charges DECIMAL(10, 2),
    total_charges DECIMAL(10, 2),
    satisfaction_score INT CHECK (satisfaction_score BETWEEN 1 AND 10),
    contract_type VARCHAR(50),
    internet_service VARCHAR(50),
    phone_service VARCHAR(10),
    online_security VARCHAR(10),
    streaming_tv VARCHAR(10),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Customer churn events (fact table)
CREATE TABLE customer_churn_events (
    churn_event_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    churn_date DATE,
    churned BOOLEAN NOT NULL,
    churn_reason VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id)
);

-- RFM Scores
CREATE TABLE rfm_scores (
    rfm_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    recency_score INT CHECK (recency_score BETWEEN 1 AND 5),
    frequency_score INT CHECK (frequency_score BETWEEN 1 AND 5),
    monetary_score INT CHECK (monetary_score BETWEEN 1 AND 5),
    rfm_segment INT,
    customer_segment VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id)
);

-- Churn predictions
CREATE TABLE churn_predictions (
    prediction_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    prediction_date DATE NOT NULL,
    churn_probability DECIMAL(5, 4),
    predicted_churn BOOLEAN,
    model_name VARCHAR(50),
    confidence_score DECIMAL(5, 4),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id)
);

-- Customer segments (for targeting)
CREATE TABLE customer_segments (
    segment_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    segment_name VARCHAR(50),
    churn_risk_level VARCHAR(20),
    retention_priority INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id)
);

-- Indexes
CREATE INDEX idx_customer_churn ON customer_churn_events(customer_id, churned);
CREATE INDEX idx_customer_tenure ON dim_customers(tenure_months);
CREATE INDEX idx_rfm_segment ON rfm_scores(customer_segment);
CREATE INDEX idx_churn_pred_prob ON churn_predictions(churn_probability DESC);
CREATE INDEX idx_segment_churn_risk ON customer_segments(churn_risk_level);

-- ============================================================================
-- UTILITY TABLES (Across Projects)
-- ============================================================================

-- Error logs (for all projects)
CREATE TABLE error_logs (
    log_id SERIAL PRIMARY KEY,
    project_name VARCHAR(100),
    error_type VARCHAR(100),
    error_message TEXT,
    error_context JSONB,
    severity VARCHAR(20),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved BOOLEAN DEFAULT FALSE
);

-- Data quality checks (for all projects)
CREATE TABLE data_quality_checks (
    check_id SERIAL PRIMARY KEY,
    project_name VARCHAR(100),
    table_name VARCHAR(100),
    check_type VARCHAR(100),
    status VARCHAR(20),
    rows_checked INT,
    rows_passed INT,
    rows_failed INT,
    check_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_error_project ON error_logs(project_name, timestamp);
CREATE INDEX idx_dq_check_status ON data_quality_checks(status);

-- ============================================================================
-- SAMPLE QUERIES FOR EACH PROJECT
-- ============================================================================

-- PROJECT 1: A/B Test Analysis
-- SELECT variant,
--        COUNT(*) as total_users,
--        SUM(CAST(converted AS INT)) as conversions,
--        ROUND(SUM(CAST(converted AS INT))::NUMERIC / COUNT(*), 4) as conversion_rate,
--        ROUND(AVG(revenue), 2) as avg_revenue
-- FROM ab_test_events
-- WHERE timestamp BETWEEN '2024-01-01' AND '2024-12-31'
-- GROUP BY variant;

-- PROJECT 2: Inventory Analysis
-- SELECT p.product_name,
--        SUM(st.quantity_sold) as total_sold,
--        ROUND(AVG(st.quantity_sold), 2) as avg_daily_sales,
--        il.reorder_point,
--        il.economic_order_quantity
-- FROM sales_transactions st
-- JOIN dim_products p ON st.product_id = p.product_id
-- LEFT JOIN inventory_levels il ON st.product_id = il.product_id
-- WHERE st.date >= CURRENT_DATE - INTERVAL '90 days'
-- GROUP BY p.product_name, il.reorder_point, il.economic_order_quantity;

-- PROJECT 3: Churn Risk Segments
-- SELECT cs.segment_name,
--        COUNT(DISTINCT c.customer_id) as customer_count,
--        ROUND(AVG(c.tenure_months), 1) as avg_tenure,
--        ROUND(AVG(c.monthly_charges), 2) as avg_monthly_charge,
--        COUNT(DISTINCT CASE WHEN cce.churned THEN c.customer_id END) as churned_customers,
--        ROUND(COUNT(DISTINCT CASE WHEN cce.churned THEN c.customer_id END)::NUMERIC
--              / COUNT(DISTINCT c.customer_id), 4) as churn_rate
-- FROM customer_segments cs
-- JOIN dim_customers c ON cs.customer_id = c.customer_id
-- LEFT JOIN customer_churn_events cce ON c.customer_id = cce.customer_id
-- GROUP BY cs.segment_name
-- ORDER BY churn_rate DESC;

-- ============================================================================
-- END OF SQL SCHEMAS
-- ============================================================================
