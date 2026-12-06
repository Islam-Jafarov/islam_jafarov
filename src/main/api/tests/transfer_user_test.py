import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as AccountCrud
from src.main.api.models.create_transfer_request import CreateTransferRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.model_generator import RandomModelGenerator


@pytest.mark.api
class TestTransferUser:
    def test_transfer(self, api_manager: ApiManager, create_user_request: CreateUserRequest, create_accounts_with_deposites, db_session: Session):
        sender_account, receiver_account = create_accounts_with_deposites
        sender_id = sender_account.id
        receiver_id = receiver_account.id

        db_session.expire_all()
        account_from_db = AccountCrud.get_account_by_id(db_session, sender_id)
        assert account_from_db is not None, 'Аккаунт не создан: записи нет в БД'
        # sender_balance_before_deposit = account_from_db.balance

        db_session.expire_all()
        sender_before_transfer = AccountCrud.get_account_by_id(db_session, sender_id)
        receiver_before_transfer = AccountCrud.get_account_by_id(db_session, receiver_id)
        assert sender_before_transfer is not None and receiver_before_transfer is not None
        sender_balance_before = sender_before_transfer.balance
        receiver_balance_before = receiver_before_transfer.balance


        transfer_request = RandomModelGenerator.generate(CreateTransferRequest, fromAccountId=sender_id, toAccountId=receiver_id)
        transfer_response = api_manager.user_steps.create_transfer(create_user_request, transfer_request)

        transactions_response = api_manager.user_steps.get_transactions(create_user_request, receiver_id)
        assert round(transfer_response.fromAccountIdBalance, 2) == round(sender_balance_before - transfer_request.amount, 2)
        assert round(transactions_response.balance, 2) == round(receiver_balance_before + transfer_request.amount, 2)

        db_session.expire_all()
        sender_after = AccountCrud.get_account_by_id(db_session, sender_id)
        receiver_after = AccountCrud.get_account_by_id(db_session, receiver_id)
        assert sender_after is not None and receiver_after is not None
        assert round(sender_after.balance, 2) == round(sender_balance_before - transfer_request.amount, 2)
        assert round(receiver_after.balance, 2) == round(receiver_balance_before + transfer_request.amount, 2)

    @pytest.mark.parametrize("invalid_amount", [499, 0, -100])
    def test_transfer_invalid_amount(self, api_manager: ApiManager, create_user_request: CreateUserRequest, create_accounts_with_deposites, db_session: Session, invalid_amount: float):
        sender_account, receiver_account = create_accounts_with_deposites
        sender_id = sender_account.id
        receiver_id = receiver_account.id

        db_session.expire_all()
        sender_before = AccountCrud.get_account_by_id(db_session, sender_id)
        receiver_before = AccountCrud.get_account_by_id(db_session, receiver_id)
        assert sender_before is not None and receiver_before is not None
        sender_balance_before = sender_before.balance
        receiver_balance_before = receiver_before.balance

        invalid_transfer_request = CreateTransferRequest(fromAccountId=sender_id, toAccountId=receiver_id, amount=invalid_amount)
        api_manager.user_steps.create_invalid_transfer(create_user_request, invalid_transfer_request)

        db_session.expire_all()
        sender_after = AccountCrud.get_account_by_id(db_session, sender_id)
        receiver_after = AccountCrud.get_account_by_id(db_session, receiver_id)
        assert sender_after is not None and receiver_after is not None
        assert sender_after.balance == sender_balance_before
        assert receiver_after.balance == receiver_balance_before