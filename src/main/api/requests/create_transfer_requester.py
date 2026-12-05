import requests

from src.main.api.models.create_transfer_request import CreateTransferRequest
from src.main.api.models.create_transfer_response import CreateTransferResponse
from src.main.api.requests.requester import Requester


class CreateTransferRequester(Requester):
    def post(self, create_transfer_request: CreateTransferRequest) -> CreateTransferResponse:
        url=f"{self.base_url}/account/transfer"
        response=requests.post(
            url=url,
            json=create_transfer_request.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)

        return CreateTransferResponse(**response.json())