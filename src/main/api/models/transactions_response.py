from src.main.api.models.base_model import BaseModel


class TransactionItem(BaseModel):
    transactionId: int | None = None
    type: str | None = None
    amount: float | None = None
    fromAccountId: int | None = None
    toAccountId: int | None = None
    createdAt: str | None = None
    creditId: int | None = None

class TransactionsResponse(BaseModel):
    id: int | None = None
    number: str | None = None
    balance: float | None = None
    transactions: list[TransactionItem] = []