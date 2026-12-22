# Customer Churn Data Dictionary

| Field | Type | Definition |
|---|---|---|
| `customer_id` | String | Unique customer identifier |
| `customer_segment` | String | `Starter`, `Growth`, or `Enterprise` |
| `contract_type` | String | `Month-to-month`, `One year`, or `Two year` |
| `tenure_months` | Integer | Active months with the business |
| `tenure_cohort` | String | `0-12 Months`, `13-24 Months`, `25-48 Months`, `49+ Months` |
| `payment_method` | String | Billing/payment channel |
| `internet_service` | String | Service tier (`DSL`, `Fiber optic`, `No`) |
| `monthly_charges` | Float | Monthly recurring revenue (MRR) per customer |
| `total_charges` | Float | Cumulative billed charges |
| `churn_flag` | Integer | `1` = churned, `0` = retained |
| `churn` | String | `Yes` or `No` |
| `revenue_at_risk` | Float | `monthly_charges * churn_flag` |
| `retained_revenue` | Float | `monthly_charges * (1 - churn_flag)` |
