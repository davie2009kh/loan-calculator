
S = int(input('Greq tramadrvox varki gumarayin chapy: '))
annual_rate = float(input('Greq tramadrvox varki tarekan tokosadruyqy: '))
n = int(input('Greq tramadrvox varki marman jamkety(amisnerov): '))

i = annual_rate / 12
A = S * (i * (1 + i)**n) / ((1 + i)**n - 1)

print(f"\nԱմսական վճար: {A:.2f} դրամ\n")
print(f"{'Ամիս':<6} | {'Վճար':<12} | {'Տոկոս':<12} | {'Մայր գումար':<14} | {'Մնացորդ':<12}")
print("-" * 66)

balance = S
total_interest = 0

for month in range(1, n + 1):
    interest = balance * i
    principal = A - interest
    balance -= principal

    total_interest += interest

    print(f"{month:<6} | {A:<12.2f} | {interest:<12.2f} | {principal:<14.2f} | {max(0, balance):<12.2f}")

print("\n" + "=" * 66)
print(f"Մայր գումար՝ {S:.2f} դրամ")
print(f"Ընդհանուր տոկոսագումար՝ {total_interest:.2f} դրամ")
print(f"Ընդհանուր վճարվող գումար՝ {S + total_interest:.2f} դրամ")
print("=" * 66)
