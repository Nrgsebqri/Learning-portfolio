"""Analytics workflow: descriptive, diagnostic, predictive, prescriptive."""
sales=[120,135,128,150,142,160,155]
print("descriptive: mean",round(sum(sales)/len(sales),1),"max",max(sales))
print("diagnostic: growth weeks",[i for i in range(1,len(sales)) if sales[i]>sales[i-1]])
print("predictive: next week naive forecast",sales[-1]+(sales[-1]-sales[-2]))
print("prescriptive: invest in the channel behind week",sales.index(max(sales))+1)
