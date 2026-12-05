from typing import Annotated
from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel

class CreateTransferRequest(BaseModel):
    fromAccountId: int
    toAccountId: int
    amount: Annotated[float, CreationRule(regex=r'^([1-8][0-9]{3}\.[0-9]{1,2}|9000\.0{1,2})$')]