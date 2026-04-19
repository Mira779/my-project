def voucher_main():   
    sizes = {
        'B' : 4370,
        28 : 4370,
        26 : 4370,
        24 : 2720,
        22 : 2570,
        20 : 2150,
        18 : 1470,
        16 : 1400,
        14 : 1080,
        12 : 780,
        10 : 580,
        8 : 60,
        'repay' : 165,
        'waste' : 0
    }

    voucher = {}
    viss_to_kg = 1.62   
    yuan_to_kyat_rate = 0.0018
    grand_total = 0.0

    for size,price_per_kg in sizes.items():
        amount_input = input(f"Size {size} | Price {price_per_kg} | weight(Viss): ")
        if amount_input.strip() == '':
            continue
        try:
            amount_viss = float(amount_input)
        except ValueError:
            print("Invalid number, skipped.")
            continue
        weight_kg = amount_viss * viss_to_kg
        total_yuan = weight_kg * price_per_kg

        voucher[size] = {
            "size" : size,
            "viss" : amount_viss,
            "price" : price_per_kg,
            "total" : total_yuan
        }
        grand_total += total_yuan

    grand_total_kyat = grand_total / yuan_to_kyat_rate
    print("\n---------- VOUCHER ----------")
    print('-' * 50)
    
    for size, item in voucher.items():
        print(f"{item['size']:<5} | {item['viss']:<10} | {item['price']:<10} | {item['total']:<15,.4f}")
    
    print("=" * 50)
    print(f"Grand Total: {grand_total:,.4f} CNY || IN KYATS: {grand_total_kyat:,.0f} Ks")
    print('*' * 50)

if __name__ == "__main__":
    voucher_main()