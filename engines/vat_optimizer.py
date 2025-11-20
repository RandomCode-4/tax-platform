def vat_optimizer(revenue, material_costs, labor_costs):
    input_vat = material_costs * 0.19
    output_vat = revenue * 0.19

    net_regular = revenue - material_costs - labor_costs + input_vat - output_vat
    net_klein = revenue - material_costs - labor_costs

    if net_regular > net_klein:
        return {"best": "regular", "net_income": net_regular}
    return {"best": "kleinunternehmer", "net_income": net_klein}
