import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as AccountCrud
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_deposit_request import CreateDepositRequest


@pytest.mark.api
class TestCreateDeposit:
    def test_create_deposit(self, api_manager: ApiManager, create_user_request: CreateUserRequest, db_session: Session):

        account_response = api_manager.user_steps.create_account(create_user_request)
        assert account_response.balance == 0
        account_id = account_response.id

        account_from_db = AccountCrud.get_account_by_id(db_session, account_response.id)
        assert account_from_db is not None, 'Аккаунт не создан: записи нет в БД'
        assert account_from_db.id == account_response.id, 'Аккаунт не создан: ID аккаунта нет в БД'
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в БД'

        balance_before = account_from_db.balance

        request = CreateDepositRequest(accountId=account_id, amount=1000)

        response = api_manager.user_steps.create_deposit(create_user_request, request)
        assert response.balance == request.amount == 1000

        db_session.expire_all()
        account_balance_after = AccountCrud.get_account_by_id(db_session, account_id)
        assert account_balance_after is not None, "Счёт не найден в БД"
        assert account_balance_after.balance == balance_before + request.amount, "Баланс счёта в БД не увеличился на сумму депозита"



    def test_create_invalid_deposit(self, api_manager: ApiManager, create_user_request: CreateUserRequest, db_session: Session):
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        api_manager.admin_steps.create_user(user_request)

        account_response = api_manager.user_steps.create_account(create_user_request)
        assert account_response.balance == 0

        request = CreateDepositRequest(accountId=account_response.id, amount=999)

        response = api_manager.user_steps.create_invalid_deposit(user_request, request)
        assert response.status_code == 400

        db_session.expire_all()
        account_after = AccountCrud.get_account_by_id(db_session, account_response.id)
        assert account_after is not None
        assert account_after.balance == 0