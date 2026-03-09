"""Generate simulated account transaction data with attrition patterns."""
import pandas as pd
import numpy as np

np.random.seed(42)
n_accounts = 1000
months = 12

records = []
for acc_id in range(n_accounts):
    is_churner = np.random.random() < 0.15
    base_inflow = np.random.uniform(2000, 10000)
    base_outflow = base_inflow * np.random.uniform(0.6, 0.95)
    for m in range(months):
        inflow_mult = 1.0
        outflow_mult = 1.0
        if is_churner and m >= 8:  # Attrition signals in last 4 months
            inflow_mult = max(0.3, 1 - (m - 7) * 0.2)
            outflow_mult = 1 + (m - 7) * 0.15
        records.append({
            'account_id': f'A{str(acc_id).zfill(5)}',
            'month': m + 1,
            'inflow': round(base_inflow * inflow_mult * np.random.uniform(0.85, 1.15), 2),
            'outflow': round(base_outflow * outflow_mult * np.random.uniform(0.85, 1.15), 2),
            'transaction_count': max(1, int(np.random.poisson(15) * (inflow_mult if is_churner and m >= 8 else 1))),
            'support_tickets': np.random.poisson(0.5 if not (is_churner and m >= 9) else 3),
            'is_churner': int(is_churner)
        })

df = pd.DataFrame(records)
df.to_csv('data/account_transactions.csv', index=False)
print(f"Generated {len(df)} records for {n_accounts} accounts ({df[df['is_churner']==1]['account_id'].nunique()} churners)")
