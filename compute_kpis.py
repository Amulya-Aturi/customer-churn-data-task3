import pandas as pd

df = pd.read_csv("data/customer_churn_clean.csv")
total = len(df)
churn_rate = df["churn_flag"].mean()
retention_rate = 1 - churn_rate
rev_at_risk = df["revenue_at_risk"].sum()
avg_tenure = df["tenure_months"].mean()

print(f"Customers: {total}")
print(f"Churn Rate: {churn_rate:.2%}")
print(f"Retention Rate: {retention_rate:.2%}")
print(f"Revenue at Risk (MRR): ${rev_at_risk:,.2f}")
print(f"Avg Tenure (months): {avg_tenure:.2f}")
print("\nChurn by Contract:")
print(df.groupby("contract_type")["churn_flag"].mean().mul(100).round(1))
