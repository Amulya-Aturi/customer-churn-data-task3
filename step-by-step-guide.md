# Step-by-Step Guide: Business KPI Dashboard

1. **Inspect Data:** Open `data/customer_churn_clean.csv` and confirm zero missing values in key fields.
2. **Define KPIs:**
   - Churn Rate = Churned Customers / Total Customers
   - Retention Rate = (Total Customers - Churned Customers) / Total Customers
   - Revenue at Risk = Sum of `monthly_charges` where `churn_flag = 1`
   - Tenure KPIs = Average `tenure_months` and distribution across `tenure_cohort`
3. **Add Filters:** Contract Type, Tenure Cohort, Payment Method, and Customer Segment.
4. **Visualize with Accessibility:** Use colorblind-safe contrast (navy, teal, amber, coral) and direct value labels.
5. **Publish & Submit:** Upload to GitHub; optionally publish to Looker Studio / Power BI / Tableau and paste the link in `README.md`.
