from typing import Annotated
from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel

class CreateDepositRequest(BaseModel):
    accountId: int
    amount: Annotated[float, CreationRule(regex=r'8[0-9]{3}\.[0-9]{2}')]