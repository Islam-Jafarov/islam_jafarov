import requests

from src.main.api.models.credit_user_repay_request import CreditUserRepayRequest
from src.main.api.models.credit_user_repay_response import CreditUserRepayResponse
from src.main.api.requests.requester import Requester

class CreditUserRepayRequester(Requester):
    def post(self, credit_user_repay_request: CreditUserRepayRequest) -> CreditUserRepayResponse:
        url = f"{self.base_url}/credit/repay"
        response = requests.post(
            url=url,
            json=credit_user_repay_request.model_dump(),
            headers=self.headers,
        )
        self.response_spec(response)
        return CreditUserRepayResponse(**response.json())