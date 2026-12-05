from typing import Annotated
from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel

class CreditUserRequest(BaseModel):
    accountId: int
    amount: Annotated[float, CreationRule(regex=r'^([5-9][0-9]{3}\.[0-9]{1,2}|1[0-4][0-9]{3}\.[0-9]{1,2}|15000\.0{1,2})$')]
    termMonths: Annotated[int, CreationRule(regex=r'^(1[0-2]|[1-9])$')]