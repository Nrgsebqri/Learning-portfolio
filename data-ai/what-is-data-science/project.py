"""What data scientists do: map a business question to a data task."""
tasks={"Why are users leaving?":"classification / churn model",
       "How many will buy next month?":"regression / forecasting",
       "Which customers are similar?":"clustering / segmentation",
       "Is this transaction fraud?":"anomaly detection"}
for q,t in tasks.items(): print(q,"->",t)
