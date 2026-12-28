"""Honest model evaluation: confusion matrix, precision, recall, F1."""
y_true = [1,1,0,0,1,0,1,0,0,1,1,0]
y_pred = [1,0,0,0,1,1,1,0,1,1,0,0]
tp=sum(a==1 and b==1 for a,b in zip(y_true,y_pred)); fp=sum(a==0 and b==1 for a,b in zip(y_true,y_pred))
fn=sum(a==1 and b==0 for a,b in zip(y_true,y_pred)); tn=sum(a==0 and b==0 for a,b in zip(y_true,y_pred))
prec=tp/(tp+fp); rec=tp/(tp+fn); print(f"TP{tp} FP{fp} FN{fn} TN{tn}")
print(f"accuracy {(tp+tn)/len(y_true):.2f} precision {prec:.2f} recall {rec:.2f} F1 {2*prec*rec/(prec+rec):.2f}")
