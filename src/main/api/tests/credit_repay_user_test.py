import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.user_fixture import CreditParameters
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.credit_user_repay_request import CreditUserRepayRequest


@pytest.mark.api
class TestCreditRequestUser:
    def test_credit_repay_user(self, api_manager: ApiManager, created_credit: CreditParameters):
        request = CreditUserRepayRequest(creditId=created_credit.credit_id, accountId=created_credit.account_id, amount=created_credit.credit_amount)
        response = api_manager.user_steps.credit_repay(created_credit.user, request)
        assert response.creditId == created_credit.credit_id
        assert response.amountDeposited == created_credit.credit_amount

    def test_credit_repay_user_bad(self, api_manager: ApiManager, created_credit: CreditParameters):
        request = CreditUserRepayRequest(creditId=created_credit.credit_id, accountId=created_credit.account_id, amount=created_credit.credit_amount)
        response = api_manager.user_steps.credit_repay(created_credit.user, request)
        assert response.creditId == created_credit.credit_id
        assert response.amountDeposited == created_credit.credit_amount

        deposit_1 = RandomModelGenerator.generate(CreateDepositRequest, accountId=created_credit.account_id)
        api_manager.user_steps.create_deposit(created_credit.user, deposit_1)

        request_2 = CreditUserRepayRequest(creditId=created_credit.credit_id, accountId=created_credit.account_id, amount=created_credit.credit_amount)
        response_2 = api_manager.user_steps.credit_invalid_repay(created_credit.user, request_2)
        assert response_2.json()["error"] == "The credit has already been repaid"