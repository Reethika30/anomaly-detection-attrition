# 🚨 Anomaly Detection for Account Attrition

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit--learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

## 🎯 Problem
Customers don't churn overnight — they show warning signs (declining usage, payment delays, expense spikes) weeks before cancellation. Catching these early enables proactive retention.

## 💡 Solution
Anomaly detection pipeline using Isolation Forest and Z-score on simulated transaction data, flagging accounts showing abnormal patterns 30+ days before attrition. Streamlit monitoring dashboard.

## 📊 Detection Methods
| Method | Use Case | Threshold |
|--------|---------|-----------|
| Isolation Forest | Multi-dimensional anomalies | Contamination=0.1 |
| Z-Score | Single-variable outliers | |z| > 2.5 |
| Rolling Average | Trend-based decline detection | 20% drop over 3 months |

## 🚀 How to Run
```bash
pip install pandas numpy scikit-learn streamlit matplotlib
python src/generate_data.py
python src/detect_anomalies.py
streamlit run src/dashboard.py
```

## 📜 License
MIT
