def vehicle_optimizer(list_price, private_use_pct, real_costs):
    one_percent_rule = list_price * 0.01 * 12
    fahrtenbuch_cost = real_costs * private_use_pct

    if one_percent_rule < fahrtenbuch_cost:
        return {"best": "1% rule", "cost": one_percent_rule}
    return {"best": "fahrtenbuch", "cost": fahrtenbuch_cost}
