"""Capstone-style mini report: question, data, finding, recommendation."""
import numpy as np
rng=np.random.default_rng(5); before=rng.normal(100,15,60); after=rng.normal(112,15,60)
print("Question: did the change improve daily signups?")
print(f"before mean {before.mean():.1f}  after mean {after.mean():.1f}  lift {(after.mean()/before.mean()-1):.1%}")
print("Recommendation: keep the change; monitor for two more weeks before scaling spend.")
