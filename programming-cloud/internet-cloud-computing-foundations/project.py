"""How a web request travels: DNS, TCP, TLS, HTTP."""
steps=["1. DNS: example.com -> IP address","2. TCP: three-way handshake",
       "3. TLS: certificates and encryption","4. HTTP: GET / returns HTML",
       "5. Browser renders; cloud scales servers behind a load balancer"]
[print(x) for x in steps]
print("IaaS=rent machines, PaaS=rent platform, SaaS=rent finished software")
