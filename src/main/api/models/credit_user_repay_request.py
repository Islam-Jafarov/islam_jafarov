from src.main.api.models.base_model import BaseModel

class CreditUserRepayRequest(BaseModel):
    creditId: int
    accountId: int
    amount: float