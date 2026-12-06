from src.main.api.models.base_model import BaseModel

class CreditUserRepayResponse(BaseModel):
    creditId: int
    amountDeposited: float