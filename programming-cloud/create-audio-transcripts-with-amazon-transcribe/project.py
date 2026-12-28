"""Rule-based chat bot: intent matching without any API key."""
import re
RULES = [(r"hello|hi|salam","Hello! How can I help?"),
         (r"price|cost","Prices depend on the project; tell me what you need."),
         (r"bye|goodbye","Goodbye!")]
def reply(msg):
    for pattern, answer in RULES:
        if re.search(pattern, msg, re.I): return answer
    return "I did not understand; try asking about prices or say hello."
for m in ["Salam!","What is the price?","bye","random text"]:
    print(m,"->",reply(m))
