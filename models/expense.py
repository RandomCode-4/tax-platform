from dataclasses import dataclass
from datetime import datetime
import uuid

@dataclass
class Expense:
    description: str
    category: str
    value_net: float
    date: datetime = datetime.now()
    id: str = uuid.uuid4().hex
