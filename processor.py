from data import orders_db, TAX, D_VIP, D_REG
from utils import calc, check_and_log, fmt_money

def process_all():
    total_revenue = 0
    for o in orders_db:
        oid = o[0]
        uname = o[1]
        utype = o[2]
        items = o[3]
        st = o[4]

        if st == 3:
            check_and_log(f"Заказ {oid} пропущен (отменен)")
            continue

        raw_sum = calc(items)

        # Расчет скидки
        if utype == "VIP":
            disc = raw_sum * D_VIP
        else:
            if utype == "REGULAR":
                disc = raw_sum * D_REG
            else:
                if raw_sum > 2000:
                    disc = raw_sum * 0.02
                else:
                    disc = 0

        after_disc = raw_sum - disc
        tax_val = after_disc * TAX
        final_sum = after_disc + tax_val

        # Расчет доставки
        if final_sum > 10000:
            ship = 0
        else:
            ship = 500

        grand_total = final_sum + ship

        if st == 2:
            total_revenue += grand_total
            status_text = "ОПЛАЧЕН"
        else:
            status_text = "ОЖИДАЕТ ОПЛАТЫ"

        print("====================================")
        print(f"Чек по заказу #{oid} для {uname} ({utype})")
        for item in items:
            print(f"  - {item['name']} x{item['qty']} = {fmt_money(item['price'] * item['qty'])}")
        print(f"Сумма без скидки: {fmt_money(raw_sum)}")
        print(f"Скидка: {fmt_money(disc)}")
        print(f"Налог (20%): {fmt_money(tax_val)}")
        print(f"Доставка: {fmt_money(ship)}")
        print(f"ИТОГО К ОПЛАТЕ: {fmt_money(grand_total)}")
        print(f"Статус: {status_text}")
        print("====================================\n")

        check_and_log(f"Обработан заказ {oid} на сумму {fmt_money(grand_total)}")

    return total_revenue
