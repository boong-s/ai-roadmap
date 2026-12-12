f = input("What ")


def estimate_tokens(t):
    a = t.split()
    return (len(a)*1.3)
def estimate_cost(st):
    dg=0.5
    return ((dg*float(st))/1000000)

#print(estimate_tokens(f))
print(f"So tien can thanh toan la: {estimate_cost(estimate_tokens(f)):.6f} USD")