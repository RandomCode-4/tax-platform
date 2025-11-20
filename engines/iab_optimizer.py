def iab_benefit(planned_investment, tax_rate_effective):
    deduction = planned_investment * 0.50
    tax_savings_now = deduction * tax_rate_effective
    return {
        "iab_deduction": deduction,
        "tax_saved": tax_savings_now
    }
