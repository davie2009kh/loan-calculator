S = int(input('Greq tramadrvox varki gumarayin chapy: '))       # Վարկի գումարը (դրամ)
annual_rate = float(input('Greq tramadrvox varki tarekan tokosadruyqy: ')) # Տարեկան տոկոսադրույքը (16%)
n = int(input('Greq tramadrvox varki marman jamkety(amisnerov): ')) # Ժամկետը (ամիս)

i = annual_rate / 12          # Ամսական տոկոսադրույք
principal = S / n             # Ամսական հաստատուն մայր գումար

print(f"Ամսական հաստատուն մայր գումար: {principal:.2f} դրամ\n")
print(f"{'Ամիս':<6} | {'Վճար':<12} | {'Տոկոս':<12} | {'Մայր գումար':<14} | {'Մնացորդ':<12}")
print("-" * 66)

balance = S
total_payment = 0
total_interest = 0

for month in range(1, n + 1):
    interest = balance * i            # Ընթացիկ ամսվա տոկոսագումար
    payment = principal + interest    # Ընթացիկ ամսվա ընդհանուր վճար
    balance -= principal              # Նոր մնացորդ

    total_payment += payment
    total_interest += interest

    print(f"{month:<6} | {payment:<12.2f} | {interest:<12.2f} | {principal:<14.2f} | {max(0, balance):<12.2f}")

print("-" * 66)
print(f"Ընդհանուր վճարվող գումար: {total_payment:.2f} դրամ")
print(f"Ընդհանուր տոկոսագումար:   {total_interest:.2f} դրամ")