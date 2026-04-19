def calculate_voucher(sizes, form_data):
    total_price = 0
    total_weight = 0
    items = []

    for size in sizes:
        weight = form_data.get(f'weight_{size.id}')
        if weight and float(weight) > 0:
            weight = float(weight)
            subtotal = weight * size.price
            total_price += subtotal
            total_weight += weight

            items.append({
                'size_id' : size.id,
                'weight' : weight,
                'price' : size.price,
                'subtotal' : subtotal
            })

    return total_price, total_weight, items