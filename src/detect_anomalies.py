"""Anomaly detection using Isolation Forest and Z-Score."""
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

df = pd.read_csv('data/account_transactions.csv')

# Feature engineering: latest month metrics per account
latest = df[df['month'] == 12].copy()
early = df[df['month'] <= 3].groupby('account_id').agg(
    avg_early_inflow=('inflow', 'mean')).reset_index()
latest = latest.merge(early, on='account_id')
latest['inflow_decline'] = (latest['inflow'] - latest['avg_early_inflow']) / latest['avg_early_inflow']
latest['outflow_ratio'] = latest['outflow'] / latest['inflow'].clip(lower=1)

features = ['inflow', 'outflow', 'transaction_count', 'support_tickets', 'inflow_decline', 'outflow_ratio']
X = latest[features].fillna(0)

# Isolation Forest
iso = IsolationForest(contamination=0.1, random_state=42)
latest['anomaly_score'] = iso.fit_predict(X)
latest['is_anomaly'] = (latest['anomaly_score'] == -1).astype(int)

# Z-Score on inflow decline
latest['zscore_inflow'] = (latest['inflow_decline'] - latest['inflow_decline'].mean()) / latest['inflow_decline'].std()
latest['zscore_flag'] = (latest['zscore_inflow'].abs() > 2.5).astype(int)

# Results
anomalies = latest[latest['is_anomaly'] == 1]
print(f"Isolation Forest flagged {len(anomalies)} accounts as anomalous")
print(f"Z-Score flagged {latest['zscore_flag'].sum()} accounts")
print(f"\nOf flagged accounts, {anomalies['is_churner'].mean():.1%} were actual churners")
print(f"Precision: {anomalies['is_churner'].mean():.2f}")
latest.to_csv('data/anomaly_results.csv', index=False)
print("✅ Results saved to data/anomaly_results.csv")
