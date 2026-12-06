import pytest

from dataclasses import dataclass
from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_user_request import CreateUserRequest, CreateCreditUserRequest
from src.main.api.models.credit_user_request import CreditUserRequest


@dataclass
class CreditParameters:
    user: CreateCreditUserRequest
    account_id: int
    credit_id: int
    credit_amount: float

@pytest.fixture
def create_user_request(api_manager: ApiManager) -> CreateUserRequest:
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_credit_user_request(api_manager:ApiManager) -> CreateCreditUserRequest:
    user_request = RandomModelGenerator.generate(CreateCreditUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_account(api_manager: ApiManager, create_user_request: CreateUserRequest) -> CreateAccountResponse:
    account_response = api_manager.user_steps.create_account(create_user_request)
    assert account_response.balance == 0
    return account_response

@pytest.fixture
def create_credit_account(api_manager: ApiManager, create_credit_user_request: CreateCreditUserRequest) -> CreateAccountResponse:
    account_response = api_manager.user_steps.create_account(create_credit_user_request)
    assert account_response.balance == 0
    return account_response

@pytest.fixture
def created_credit(api_manager: ApiManager, create_credit_user_request: CreateCreditUserRequest, create_credit_account: CreateAccountResponse) -> CreditParameters:
    credit_request = RandomModelGenerator.generate(CreditUserRequest)
    credit_request.accountId = create_credit_account.id

    credit_response = api_manager.user_steps.credit_request(create_credit_user_request, credit_request)
    assert credit_response.amount == credit_request.amount

    return CreditParameters(
        user=create_credit_user_request,
        account_id=create_credit_account.id,
        credit_id=credit_response.creditId,
        credit_amount=credit_request.amount,
    )

@pytest.fixture
def create_accounts_with_deposites(api_manager: ApiManager, create_user_request: CreateUserRequest):
    account_response_1 = api_manager.user_steps.create_account(create_user_request)
    assert account_response_1.balance == 0
    account_response_2 = api_manager.user_steps.create_account(create_user_request)
    assert account_response_2.balance == 0

    deposit_request_1 = RandomModelGenerator.generate(CreateDepositRequest, accountId=account_response_1.id)
    deposit_response_1 = api_manager.user_steps.create_deposit(create_user_request, deposit_request_1)
    assert deposit_response_1.balance == deposit_request_1.amount

    deposit_request_2 = RandomModelGenerator.generate(CreateDepositRequest, accountId=account_response_2.id)
    deposit_response_2 = api_manager.user_steps.create_deposit(create_user_request, deposit_request_2)
    assert deposit_response_2.balance == deposit_request_2.amount

    return account_response_1, account_response_2