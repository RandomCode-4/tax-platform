AFA_TABLE = {
    "machine": 7,
    "vehicle": 6,
    "computer": 3,
    "tool_heavy": 5,
    "tool_small": 1
}

def calculate_afa(value_net, category, year_acquired, current_year):
    years = AFA_TABLE.get(category, 5)
    annual = value_net / years
    if current_year < year_acquired:
        return 0
    return annual
