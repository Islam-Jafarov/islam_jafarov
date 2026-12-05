import pytest

from src.main.api.models.credit_user_repay_request import CreditUserRepayRequest
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_user_request import CreditUserRequest
from src.main.api.requests.create_account_requester import CreateAccountRequester
from src.main.api.requests.create_deposit_requester import CreateDepositRequester
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.requests.credit_user_repay_requester import CreditUserRepayRequester
from src.main.api.requests.credit_user_requester import CreditUserRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs


@pytest.mark.api
class TestCreditRepayUser:
    def test_credit_repay_user(self):
        create_user_request = CreateUserRequest(username="MaxRepay1", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        create_account_response = CreateAccountRequester(
            request_spec=RequestSpecs.auth_headers(username="MaxRepay1", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()

        ).post()

        assert create_account_response.balance == 0
        account_id = create_account_response.id

        deposit_request = CreateDepositRequest(accountId=account_id, amount=8500.5)

        deposit_response = CreateDepositRequester(
            request_spec=RequestSpecs.auth_headers(username="MaxRepay1", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_ok(),
        ).post(deposit_request)

        assert deposit_response.balance == 8500.5

        credit_request = CreditUserRequest(accountId=account_id, amount=7150.5, termMonths=12)

        credit_response = CreditUserRequester(
            request_spec=RequestSpecs.auth_headers(username="MaxRepay1", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_created()
        ).post(credit_request)

        assert credit_response.amount == 7150.5
        credit_id = credit_response.creditId

        request = CreditUserRepayRequest(creditId=credit_id, accountId=account_id, amount=7150.5)

        response = CreditUserRepayRequester(
            request_spec=RequestSpecs.auth_headers(username="MaxRepay1", password="Pas!sw0rd"),
            response_spec=ResponseSpecs.request_ok(),
        ).post(request)

        assert response.creditId == credit_id
        assert response.amountDeposited == 7150.5