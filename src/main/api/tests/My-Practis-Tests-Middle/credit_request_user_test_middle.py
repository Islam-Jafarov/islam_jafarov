import pytest

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_user_request import CreditUserRequest
from src.main.api.requests.create_account_requester import CreateAccountRequester
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.requests.credit_user_requester import CreditUserRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs


@pytest.mark.api
class TestCreditRequestUser:
    def test_credit_request_user(self):
        user_request = CreateUserRequest(username="Max117", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(user_request)

        create_account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="Max117", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post()

        assert create_account_response.balance == 0
        account_id = create_account_response.id

        request = CreditUserRequest(accountId=account_id, amount=7150.5, termMonths=12)

        response = CreditUserRequester(
            request_spec=RequestSpecs.auth_headers(username="Max117", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post(request)

        assert response.amount == 7150.5