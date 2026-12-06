import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateCreditUserRequest, CreateUserRequest
from src.main.api.models.credit_user_request import CreditUserRequest


@pytest.mark.api
class TestCreditRequestUser:
    def test_credit_request_user(self, api_manager: ApiManager, create_credit_user_request: CreateCreditUserRequest, create_credit_account: CreateAccountResponse):
        request = RandomModelGenerator.generate(CreditUserRequest, accountId=create_credit_account.id)
        request.accountId = create_credit_account.id

        response = api_manager.user_steps.credit_request(create_credit_user_request, request)


        assert response.amount == request.amount
        assert response.id == create_credit_account.id

    def test_credit_request_user_bad(self, api_manager: ApiManager, create_user_request: CreateUserRequest, create_account: CreateAccountResponse):

        request = RandomModelGenerator.generate(CreditUserRequest, accountId=create_account.id)
        request.accountId = create_account.id

        api_manager.user_steps.credit_request_bad(create_user_request, request)
