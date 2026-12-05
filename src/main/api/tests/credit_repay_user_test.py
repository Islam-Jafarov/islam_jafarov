import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_user_repay_request import CreditUserRepayRequest
from src.main.api.models.credit_user_request import CreditUserRequest


@pytest.mark.api
class TestCreditRequestUser:
    def test_credit_repay_user(self, api_manager):
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        user_request.role = "ROLE_CREDIT_SECRET"
        api_manager.admin_steps.create_user(user_request)

        account_response = api_manager.user_steps.create_account(user_request)
        assert account_response.balance == 0
        account_id = account_response.id

        credit_request = RandomModelGenerator.generate(CreditUserRequest)
        credit_request.accountId = account_id

        response = api_manager.user_steps.credit_request(user_request, credit_request)
        assert response.amount == credit_request.amount
        credit_id = response.creditId
        credit_amount = credit_request.amount


        request = CreditUserRepayRequest(creditId=credit_id, accountId=account_id, amount=credit_amount)
        response = api_manager.user_steps.credit_repay(user_request, request)
        assert response.creditId == credit_id
        assert response.amountDeposited == credit_amount

    def test_credit_repay_user_bad(self, api_manager):
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        user_request.role = "ROLE_CREDIT_SECRET"
        api_manager.admin_steps.create_user(user_request)

        account_response = api_manager.user_steps.create_account(user_request)
        assert account_response.balance == 0
        account_id = account_response.id

        credit_request = RandomModelGenerator.generate(CreditUserRequest)
        credit_request.accountId = account_id

        response = api_manager.user_steps.credit_request(user_request, credit_request)
        assert response.amount == credit_request.amount
        credit_id = response.creditId
        credit_amount = credit_request.amount

        request = CreditUserRepayRequest(creditId=credit_id, accountId=account_id, amount=credit_amount)
        response = api_manager.user_steps.credit_repay(user_request, request)
        assert response.creditId == credit_id
        assert response.amountDeposited == credit_amount

        api_manager.user_steps.create_deposit(user_request, CreateDepositRequest(accountId=account_id, amount=8000.0))
        api_manager.user_steps.create_deposit(user_request, CreateDepositRequest(accountId=account_id, amount=8000.0))

        request_2 = CreditUserRepayRequest(creditId=credit_id, accountId=account_id, amount=credit_amount)
        response_2 = api_manager.user_steps.credit_invalid_repay(user_request, request_2)
        assert response_2.status_code == 409
        assert response_2.json()["error"] == "The credit has already been repaid"