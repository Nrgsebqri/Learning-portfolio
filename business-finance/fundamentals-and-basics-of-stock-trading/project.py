"""Moving-average crossover backtest on synthetic prices (educational, not advice)."""
import numpy as np
rng = np.random.default_rng(11)
price = 100*np.exp(np.cumsum(rng.normal(0.0004,0.012,500)))
def ma(x,n): return np.convolve(x,np.ones(n)/n,mode="valid")
fast, slow = ma(price,10), ma(price,30)
signal = (fast[20:]>slow).astype(int)
returns = np.diff(price[30:])/price[30:-1]
strategy = signal[:len(returns)]*returns
print("buy&hold return", round(float(price[-1]/price[30]-1),3),
      "strategy return", round(float(np.prod(1+strategy)-1),3))
