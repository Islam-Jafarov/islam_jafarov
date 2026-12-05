import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as AccountCrud
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_transfer_request import CreateTransferRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.model_generator import RandomModelGenerator


@pytest.mark.api
class TestTransferUser:
    def test_transfer(self, api_manager: ApiManager, create_user_request: CreateUserRequest, db_session: Session):
        create_sender_account = api_manager.user_steps.create_account(create_user_request)
        account_sender_id = create_sender_account.id

        account_from_db = AccountCrud.get_account_by_id(db_session, account_sender_id)
        assert account_from_db is not None, 'Аккаунт не создан: записи нет в БД'
        sender_balance_before_deposit = account_from_db.balance

        deposit_sender_request = CreateDepositRequest(accountId=account_sender_id, amount=3000)
        deposit_sender_response = api_manager.user_steps.create_deposit(create_user_request, deposit_sender_request)
        assert deposit_sender_response.balance == deposit_sender_request.amount

        db_session.expire_all()
        account_sender_after_deposit = AccountCrud.get_account_by_id(db_session, account_sender_id)
        assert account_sender_after_deposit is not None, "Счёт не найден в БД"
        assert account_sender_after_deposit.balance == sender_balance_before_deposit + deposit_sender_request.amount, (
            "Баланс счёта отправителя в БД не увеличился на сумму депозита"
        )

        create_receiver_user_request = RandomModelGenerator.generate(CreateUserRequest)
        create_receiver_user_response = api_manager.admin_steps.create_user(create_receiver_user_request)


        create_receiver_account = api_manager.user_steps.create_account(create_receiver_user_request)
        account_receiver_id = create_receiver_account.id

        account_from_db_2 = AccountCrud.get_account_by_id(db_session, account_receiver_id)
        assert account_from_db_2 is not None, 'Аккаунт не создан: записи нет в БД'

        deposit_receiver_request = CreateDepositRequest(accountId=account_receiver_id, amount=1000)

        deposit_receiver_response = api_manager.user_steps.create_deposit(create_receiver_user_request, deposit_receiver_request)
        assert deposit_receiver_response.balance == deposit_receiver_request.amount

        db_session.expire_all()
        sender_before_transfer = AccountCrud.get_account_by_id(db_session, account_sender_id)
        receiver_before_transfer = AccountCrud.get_account_by_id(db_session, account_receiver_id)
        assert sender_before_transfer is not None and receiver_before_transfer is not None
        sender_balance_before = sender_before_transfer.balance
        receiver_balance_before = receiver_before_transfer.balance


        transfer_request = CreateTransferRequest(fromAccountId=account_sender_id, toAccountId=account_receiver_id, amount=500)
        transfer_response = api_manager.user_steps.create_transfer(create_user_request, transfer_request)

        transactions_response = api_manager.user_steps.get_transactions(
            create_receiver_user_request, account_receiver_id
        )
        assert transfer_request.amount == 500
        assert transfer_response.fromAccountIdBalance == deposit_sender_response.balance - transfer_request.amount == 2500
        assert transfer_response.fromAccountId == account_sender_id
        assert transfer_response.toAccountId == account_receiver_id
        assert transactions_response.balance == deposit_receiver_response.balance + transfer_request.amount == 1500

        db_session.expire_all()
        sender_after = AccountCrud.get_account_by_id(db_session, account_sender_id)
        receiver_after = AccountCrud.get_account_by_id(db_session, account_receiver_id)
        assert sender_after is not None and receiver_after is not None
        assert sender_after.balance == sender_balance_before - transfer_request.amount
        assert receiver_after.balance == receiver_balance_before + transfer_request.amount

    def test_transfer_invalid_amount(self, api_manager: ApiManager, create_user_request: CreateUserRequest, db_session: Session):
        create_sender_account = api_manager.user_steps.create_account(create_user_request)
        assert create_sender_account.balance == 0
        account_sender_id = create_sender_account.id

        deposit_sender_request = CreateDepositRequest(accountId=account_sender_id, amount=3000)
        deposit_sender_response = api_manager.user_steps.create_deposit(create_user_request, deposit_sender_request)
        assert deposit_sender_response.balance == deposit_sender_request.amount

        create_receiver_user_request = RandomModelGenerator.generate(CreateUserRequest)
        create_receiver_user_response = api_manager.admin_steps.create_user(create_receiver_user_request)
        assert create_receiver_user_request.username == create_receiver_user_response.username
        assert create_receiver_user_request.role == create_receiver_user_response.role

        create_receiver_account = api_manager.user_steps.create_account(create_receiver_user_request)
        assert create_receiver_account.balance == 0
        account_receiver_id = create_receiver_account.id

        deposit_receiver_request = CreateDepositRequest(accountId=account_receiver_id, amount=1000)
        deposit_receiver_response = api_manager.user_steps.create_deposit(create_receiver_user_request, deposit_receiver_request)
        assert deposit_receiver_response.balance == deposit_receiver_request.amount

        db_session.expire_all()
        sender_before = AccountCrud.get_account_by_id(db_session, account_sender_id)
        receiver_before = AccountCrud.get_account_by_id(db_session, account_receiver_id)
        assert sender_before is not None and receiver_before is not None
        sender_balance_before = sender_before.balance
        receiver_balance_before = receiver_before.balance

        invalid_transfer_request = CreateTransferRequest(fromAccountId=account_sender_id, toAccountId=account_receiver_id, amount=499)
        invalid_transfer_response = api_manager.user_steps.create_invalid_transfer(create_user_request, invalid_transfer_request)
        assert invalid_transfer_response.status_code in (400, 422)

        db_session.expire_all()
        sender_after = AccountCrud.get_account_by_id(db_session, account_sender_id)
        receiver_after = AccountCrud.get_account_by_id(db_session, account_receiver_id)
        assert sender_after is not None and receiver_after is not None
        assert sender_after.balance == sender_balance_before
        assert receiver_after.balance == receiver_balance_before