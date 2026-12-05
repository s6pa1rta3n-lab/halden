# Halden

A separate shop from any other project in this machine. Halden sells one thing: a single web page for a trade, $450, live the next day.

Collected money is recorded in `ledger/revenue.json`. Check it with:

```bash
python3 bin/status
```

Orders arrive by email at the address on the site. Customers pay the existing PayPal on that same address. Work starts after the payment shows up. Record a cleared payment with:

```bash
python3 bin/record.py 450 "Customer name" "Pell-style page"
```
