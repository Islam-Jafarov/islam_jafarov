import pytest

from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_deposit_requester import CreateDepositRequester
from src.main.api.requests.create_account_requester import CreateAccountRequester
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs


@pytest.mark.api
class TestCreateDeposit:
    def test_create_deposit(self):
        create_user_request = CreateUserRequest(username="Max11xX1", password="Pas!sw0rd", role="ROLE_USER")
        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        create_account_response = CreateAccountRequester(

            request_spec=RequestSpecs.auth_headers(username="Max11xX1", password="Pas!sw0rd"),

            response_spec=ResponseSpecs.request_created()

        ).post()

        assert create_account_response.balance == 0
        account_id = create_account_response.id


        request = CreateDepositRequest(accountId=account_id, amount=1000)


        response = CreateDepositRequester(
            request_spec=RequestSpecs.auth_headers(username="Max11xX1", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_ok(),
        ).post(request)

        assert response.balance == 1000