from dataclasses import dataclass
from decimal import Decimal
from datetime import date
from enum import Enum
from uuid import UUID, uuid4


class TransactionType(Enum):
    INCOME = "income"
    EXPENSE = "expense"

@dataclass(slots=True)
class Transaction:
    amount: Decimal
    category: str
    occured_on: date
    type: TransactionType
    description: str = ""
    id: UUID = field(default_factory=uuid4)

    def __post_init__(self):
        self.category = self.category.strip().lower()
        self.description = self.description.strip()

        if self.amount <= Decimal("0"):
            raise ValueError("Amount must be greater than 0")

        if not self.category:
            raise ValueError("Category cannot be empty")

        if self.type == TransactionType.EXPENSE:
            self.amount = -abs(self.amount)

        if self.type == TransactionType.INCOME:
            self.amount = abs(self.amount)

    @property
    def is_expense(self) -> bool:
        return self.type == TransactionType.EXPENSE

    @property
    def is_income(self) -> bool:
        return self.type == TransactionType.INCOME