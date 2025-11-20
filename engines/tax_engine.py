def income_tax_table(profit):
    if profit < 10000: return 0
    if profit < 60000: return (profit - 10000) * 0.2
    return 10000 + (profit - 60000) * 0.42


def tax_einzelunternehmen(revenue, expenses):
    profit = revenue - expenses
    einkommensteuer = income_tax_table(profit)
    gewerbesteuer = max(0, profit - 24500) * 0.15

    return {
        "profit": profit,
        "ESt": einkommensteuer,
        "GewSt": gewerbesteuer,
        "total_tax": einkommensteuer + gewerbesteuer
    }


def tax_gmbh(revenue, expenses, salaries, gewerbesteuer_hebesatz=0.45):
    profit = revenue - expenses - salaries

    kst = 0.15 * profit
    soli = 0.055 * kst
    gewst = profit * (0.035 * gewerbesteuer_hebesatz)

    return {
        "profit": profit,
        "KSt": kst,
        "Soli": soli,
        "GewSt": gewst,
        "total_tax": kst + soli + gewst
    }
