# =====================================================
# Gen Z vs Millennials: Fintech & Mental Health Analyzer
# Phase: Data Preparation + Feature Engineering + EDA
# Author: Apoorva Aware
# =====================================================

import pandas as pd
import numpy as np

# =====================================================
# 1. LOAD DATASET
# =====================================================

df_raw = pd.read_csv("genz_vs_millennials_behavior_analyzer.csv")

# =====================================================
# 2. SELECT RELEVANT COLUMNS (FINTECH + MENTAL HEALTH)
# =====================================================

final_columns = [
    "user_id",
    "generation",
    "annual_income",
    "monthly_spending",
    "savings_percentage",
    "debt_amount",
    "uses_credit_card",
    "buy_now_pay_later_user",
    "subscription_services_count",
    "investment_type",
    "financial_risk_tolerance",
    "impulse_buying_score",
    "social_media_usage_hours_per_day",
    "work_life_balance_score",
    "mental_health_stress_level"
]

df = df_raw[final_columns].copy()

# =====================================================
# 3. BASIC DATA CLEANING
# =====================================================

# ---- Handle missing numeric values using MEDIAN ----
numeric_cols = [
    "annual_income",
    "monthly_spending",
    "savings_percentage",
    "debt_amount",
    "subscription_services_count",
    "impulse_buying_score",
    "social_media_usage_hours_per_day",
    "work_life_balance_score"
]

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# ---- Handle missing categorical values using MODE ----
categorical_cols = [
    "generation",
    "uses_credit_card",
    "buy_now_pay_later_user",
    "investment_type",
    "financial_risk_tolerance",
    "mental_health_stress_level"
]

for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# ---- Standardize text columns ----
for col in categorical_cols:
    df[col] = df[col].astype(str).str.strip().str.title()

# =====================================================
# 4. FINANCIAL LOGIC PROTECTION
# =====================================================

# Prevent division-by-zero issues
df["annual_income"] = df["annual_income"].replace(0, np.nan)
df["annual_income"] = df["annual_income"].fillna(df["annual_income"].median())

# =====================================================
# 5. FEATURE ENGINEERING
# =====================================================

# ---- Monthly Income ----
df["monthly_income"] = df["annual_income"] / 12

# ---- Financial Pressure Score ----
# Combines spending burden, low savings, and debt load
df["financial_pressure_score"] = (
    (df["monthly_spending"] / df["monthly_income"]) * 0.4 +
    (1 - df["savings_percentage"] / 100) * 0.3 +
    (df["debt_amount"] / df["annual_income"]) * 0.3
)

# ---- Mental Stress Numeric Mapping ----
stress_map = {"Low": 1, "Medium": 2, "High": 3}
df["stress_numeric"] = df["mental_health_stress_level"].map(stress_map)

# ---- Lifestyle Stress Indicator ----
df["lifestyle_stress_indicator"] = (
    df["impulse_buying_score"] * 0.4 +
    df["social_media_usage_hours_per_day"] * 0.3 +
    df["stress_numeric"] * 0.3
)

# =====================================================
# 6. EXPLORATORY DATA ANALYSIS (EDA)
# =====================================================

print("\n==============================")
print("EDA BLOCK 1: Financial Pressure by Generation")
print("==============================")
print(df.groupby("generation")["financial_pressure_score"].describe())

print("\n==============================")
print("EDA BLOCK 2: BNPL & Credit Card Impact")
print("==============================")
print("\nBNPL Users:")
print(df.groupby("buy_now_pay_later_user")["financial_pressure_score"].mean())

print("\nCredit Card Users:")
print(df.groupby("uses_credit_card")["financial_pressure_score"].mean())

print("\n==============================")
print("EDA BLOCK 3: Financial Pressure vs Mental Stress")
print("==============================")
print(df.groupby("mental_health_stress_level")["financial_pressure_score"].mean())

print("\nCorrelation (Pressure vs Stress):")
print(df["financial_pressure_score"].corr(df["stress_numeric"]))

print("\n==============================")
print("EDA BLOCK 4: Lifestyle Behavior & Stress")
print("==============================")
print(df[[
    "impulse_buying_score",
    "social_media_usage_hours_per_day",
    "lifestyle_stress_indicator"
]].corr())

print("\n==============================")
print("EDA BLOCK 5: Financial Pressure vs Work-Life Balance")
print("==============================")
print(df["financial_pressure_score"].corr(df["work_life_balance_score"]))

# =====================================================
# 7. FINAL DATA QUALITY CHECK
# =====================================================

print("\n==============================")
print("FINAL DATA CHECK")
print("==============================")
print(df.head())
print("\nMissing Values:\n", df.isnull().sum())
print("\nSummary Statistics:\n", df.describe())

# =====================================================
# END OF SCRIPT
# =====================================================
