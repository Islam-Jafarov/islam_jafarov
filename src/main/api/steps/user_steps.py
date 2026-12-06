from src.main.api.foundation import endpoint
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_transfer_request import CreateTransferRequest
from src.main.api.models.create_transfer_response import CreateTransferResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_user_repay_request import CreditUserRepayRequest
from src.main.api.models.credit_user_repay_response import CreditUserRepayResponse
from src.main.api.models.credit_user_request import CreditUserRequest
from src.main.api.models.credit_user_response import CreditUserResponse
from src.main.api.models.transactions_response import TransactionsResponse
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
       ).post()
        return response

    def create_deposit(self, user_request: CreateUserRequest, deposit_request: CreateDepositRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.CREATE_DEPOSIT,
            ResponseSpecs.request_ok()
        ).post(deposit_request)
        return response

    def create_invalid_deposit(self, user_request: CreateUserRequest, deposit_request: CreateDepositRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.CREATE_DEPOSIT,
            ResponseSpecs.request_bad()
        ).post(deposit_request)
        return response

    def create_transfer(self, user_request: CreateUserRequest, transfer_request: CreateTransferRequest) -> CreateTransferResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.CREATE_TRANSFER,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def create_invalid_transfer(self, user_request: CreateUserRequest, transfer_request: CreateTransferRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.CREATE_TRANSFER,
            ResponseSpecs.request_bad()
        ).post(transfer_request)
        return response

    def get_transactions(self, user_request: CreateUserRequest, id: int) -> TransactionsResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.TRANSACTIONS_HISTORY,
            ResponseSpecs.request_ok()
        ).get(id)
        return response

    def credit_request(self, user_request: CreateUserRequest, credit_request: CreditUserRequest) -> CreditUserResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def credit_request_bad(self, user_request: CreateUserRequest, credit_request: CreditUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_forbidden()
        ).post(credit_request)
        return response

    def credit_repay(self, user_request: CreateUserRequest, credit_repay_request: CreditUserRepayRequest) -> CreditUserRepayResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)
        return response

    def credit_invalid_repay(self, user_request: CreateUserRequest, credit_repay_request: CreditUserRepayRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=user_request.username, password=user_request.password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_conflict()
        ).post(credit_repay_request)
        return response