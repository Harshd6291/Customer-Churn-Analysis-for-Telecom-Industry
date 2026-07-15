-- ============================================================
-- Telecom Customer Churn - MySQL Schema
-- ============================================================

CREATE DATABASE IF NOT EXISTS telecom_churn;
USE telecom_churn;

DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customerID          VARCHAR(20) PRIMARY KEY,
    gender               VARCHAR(10),
    SeniorCitizen        TINYINT,
    Partner               VARCHAR(5),
    Dependents            VARCHAR(5),
    tenure                INT,
    PhoneService          VARCHAR(5),
    MultipleLines         VARCHAR(20),
    InternetService       VARCHAR(15),
    OnlineSecurity        VARCHAR(20),
    OnlineBackup          VARCHAR(20),
    DeviceProtection      VARCHAR(20),
    TechSupport           VARCHAR(20),
    StreamingTV           VARCHAR(20),
    StreamingMovies       VARCHAR(20),
    Contract              VARCHAR(20),
    PaperlessBilling      VARCHAR(5),
    PaymentMethod         VARCHAR(30),
    MonthlyCharges        DECIMAL(8,2),
    TotalCharges          DECIMAL(10,2),
    Churn                 VARCHAR(5)
);

-- Helpful indexes for common aggregation queries
CREATE INDEX idx_contract ON customers(Contract);
CREATE INDEX idx_churn ON customers(Churn);
CREATE INDEX idx_payment ON customers(PaymentMethod);
