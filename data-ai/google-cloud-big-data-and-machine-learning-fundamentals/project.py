"""Cloud ML concepts: batch vs online prediction cost sketch."""
for requests in [1000,100000,10000000]:
    batch=requests*0.0002; online=requests*0.002
    print(f"{requests:>9,} requests  batch ${batch:,.2f}  online ${online:,.2f}")
print("BigQuery=warehouse, Dataflow=streaming ETL, Vertex AI=training/serving")
