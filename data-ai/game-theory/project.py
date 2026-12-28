"""Prisoner's dilemma: tit-for-tat vs always-defect tournament."""
payoff = {("C","C"):(3,3),("C","D"):(0,5),("D","C"):(5,0),("D","D"):(1,1)}
def play(a,b,rounds=200):
    sa=sb=0; ha=hb="C"
    for _ in range(rounds):
        ma = "C" if a=="coop" else "D" if a=="defect" else hb
        mb = "C" if b=="coop" else "D" if b=="defect" else ha
        pa,pb = payoff[(ma,mb)]; sa+=pa; sb+=pb; ha,hb = ma,mb
    return sa,sb
for a in ["coop","defect","tft"]:
    for b in ["coop","defect","tft"]:
        print(a,"vs",b,play(a,b))
