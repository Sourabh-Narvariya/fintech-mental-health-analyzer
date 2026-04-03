# Gen Z vs Millennials – Fintech Behavior & Mental Health Analyzer

This project analyzes how **Gen Z** and **Millennials** use fintech products and how that usage relates to their **financial pressure** and **mental health stress levels**.

> Base dataset and initial project idea inspired by `aapurwah/GenZ-vs-Millennials-Fintech-Mental-Health-Analyzer`.  
> Extended analysis, documentation, and case-study framing by **Sourabh Narvariya**.

---

## 🎯 Project Overview

The goal of this project is to understand the relationship between:

- Fintech usage (credit cards, BNPL, subscriptions, investments)  
- Financial pressure and money-related behavior  
- Mental health stress and work-life balance  

The project is structured like a **business case study** that a fintech or analytics team could use to identify at-risk customer segments and design better financial wellness interventions.

---

## 📂 Dataset & Key Features

Generations covered:

- **Gen Z**
- **Millennials**

Key columns used: [page:10]

- **Financial**
  - `annual_income`
  - `monthly_spending`
  - `savings_percentage`
  - `debt_amount`
- **Fintech usage**
  - `uses_credit_card`
  - `buy_now_pay_later_user`
  - `subscription_services_count`
  - `investment_type`
- **Behavioral**
  - `impulse_buying_score`
  - `social_media_usage_hours_per_day`
- **Well-being**
  - `mental_health_stress_level`
  - `work_life_balance_score`
- **Segmentation**
  - `generation` (Gen Z / Millennial)

---

## 🧠 Methodology & Analytics Approach

1. **Data Curation & Validation**  
   - Focused on fintech and well-being variables.  
   - Ensured values are financially realistic and consistent.

2. **Feature Engineering**  
   - **Financial Pressure Score**  
     - Combines high spending, low savings, and higher debt load into a single indicator.  
   - **Lifestyle Stress Indicator**  
     - Combines impulse buying, digital exposure, and stress level.

3. **Exploratory Data Analysis (EDA)**  
   - Group comparisons: Gen Z vs Millennials.  
   - Correlation analysis between fintech usage, financial pressure, and mental stress.  
   - Hypothesis-driven EDA (e.g., “BNPL users have higher financial pressure”).

4. **Dashboard Design**  
   - Executive-style **Power BI** dashboard to summarize key patterns and segment-level risks.

---

## ❓ Key Questions Answered

- Do **Gen Z** users experience higher financial pressure than **Millennials**?  
- Is **BNPL** and **credit card** usage associated with increased financial stress?  
- How does **financial pressure** relate to **mental health stress levels**?  
- Do lifestyle behaviors (impulse buying, social media usage) amplify stress?  
- Does financial pressure impact **work-life balance**?

---

## 📈 Dashboard Overview (Power BI)

The Power BI dashboard is designed to help stakeholders quickly understand:

- Gen Z vs Millennials **financial pressure comparison**  
- Impact of **BNPL & credit card usage** on financial stress  
- Relationship between **financial pressure** and **mental health stress**  
- How **lifestyle behavior** (impulse buying, social media) amplifies stress  
- Link between **financial pressure** and **work-life balance**

**Primary KPIs:**

- Financial Pressure Score  
- Lifestyle Stress Indicator  
- BNPL usage rate  
- Average work-life balance score  

---

## 🔑 Sample Insights (Data-Backed)

Some of the types of insights this analysis surfaces: [page:10]

- Gen Z users show a higher average **financial pressure** than Millennials.  
- BNPL users exhibit higher financial pressure compared to non-users.  
- Credit card users also show an elevated financial pressure score.  

(Exact numbers and visuals are presented in the notebook / Power BI dashboard.)

---

## 🛠 Tools & Technologies

- **Python**: `pandas`, `numpy` for data wrangling and feature engineering  
- **Analytics**: Correlation analysis, group comparison, hypothesis-driven EDA  
- **Visualization**: Power BI dashboard (and can be extended with matplotlib/seaborn)  
- **Documentation**: GitHub, Markdown for case-study style reporting  

---

## 🚀 How to Use This Project

1. **Clone the repository**
   ```bash
   git clone https://github.com/Sourabh-Narvariya/fintech-mental-health-analyzer.git
   cd fintech-mental-health-analyzer
   ```

2. **Explore the dataset**
   - Open the CSV file in your preferred tool (Python, Excel, etc.).

3. **Run the analysis**
   - Use the Python script / notebook (to be added under `notebooks/`) to reproduce the feature engineering and EDA.

4. **View the dashboard**
   - Open the Power BI report (if shared) or recreate visuals using the provided logic.

---

## 💼 Resume-Friendly Description

> **Gen Z vs Millennials – Fintech & Mental Health Analytics**  
> • Analyzed fintech usage and mental-health stress patterns across Gen Z and Millennial users using Python and Power BI.  
> • Engineered composite scores for financial pressure and lifestyle stress to quantify risk segments.  
> • Identified behavior and product usage patterns (BNPL, credit cards) associated with higher financial stress and poorer work-life balance.

---

## 📎 Author

Project documented by **Sourabh Narvariya**
