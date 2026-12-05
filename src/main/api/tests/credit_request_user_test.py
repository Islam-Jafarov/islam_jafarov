import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_user_request import CreditUserRequest


@pytest.mark.api
class TestCreditRequestUser:
    def test_credit_request_user(self, api_manager):
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        user_request.role = "ROLE_CREDIT_SECRET"
        api_manager.admin_steps.create_user(user_request)

        account_response = api_manager.user_steps.create_account(user_request)
        assert account_response.balance == 0
        account_id = account_response.id

        request = CreditUserRequest(accountId=account_id, amount=5000, termMonths=12)
        request.accountId = account_id

        response = api_manager.user_steps.credit_request(user_request, request)


        assert response.amount == request.amount
        assert response.id == account_id

    def test_credit_request_user_bad(self, api_manager):
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        user_request.role = "ROLE_USER"
        api_manager.admin_steps.create_user(user_request)

        account_response = api_manager.user_steps.create_account(user_request)
        assert account_response.balance == 0
        account_id = account_response.id

        request = CreditUserRequest(accountId=account_id, amount=5000, termMonths=12)
        request.accountId = account_id

        response = api_manager.user_steps.credit_request_bad(user_request, request)

        assert response.status_code == 403
