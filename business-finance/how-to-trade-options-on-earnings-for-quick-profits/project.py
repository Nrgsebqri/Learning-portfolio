"""Options payoff at expiry (educational)."""
import numpy as np
S = np.arange(80,121,10); K, premium = 100, 3
call = np.maximum(S-K,0)-premium; put = np.maximum(K-S,0)-premium
for s,c,p in zip(S,call,put): print(f"price {s:3d}  call {c:6.1f}  put {p:6.1f}")
