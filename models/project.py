from dataclasses import dataclass, field
from typing import List

@dataclass
class Material:
    item: str
    qty: float
    unit_price: float

    @property
    def total(self):
        return self.qty * self.unit_price


@dataclass
class Labor:
    role: str
    hours: float
    rate: float

    @property
    def total(self):
        return self.hours * self.rate


@dataclass
class Project:
    name: str
    materials: List[Material] = field(default_factory=list)
    labor: List[Labor] = field(default_factory=list)
    overhead_pct: float = 0.15
    vat_rate: float = 0.19

    def material_cost(self):
        return sum(m.total for m in self.materials)

    def labor_cost(self):
        return sum(l.total for l in self.labor)

    def overhead_cost(self):
        return (self.material_cost() + self.labor_cost()) * self.overhead_pct

    def net_cost(self):
        return self.material_cost() + self.labor_cost() + self.overhead_cost()

    def gross_price(self, margin_pct=0.25):
        base = self.net_cost() * (1 + margin_pct)
        return base * (1 + self.vat_rate)
