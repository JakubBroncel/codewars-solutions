def rental_car_cost(d):
    price_per_day = 40
    discount_after_7_days = -50
    discount_after_3_days = -20
    if d >= 7:
        return (d * price_per_day) + discount_after_7_days
    if d >= 3:
        return (d * price_per_day) + discount_after_3_days
    return d * price_per_day