from enum import Enum

from src.main.api.models.base_model import BaseModel
from typing import Optional, Type
from dataclasses import dataclass

from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_deposit_responce import CreateDepositResponse
from src.main.api.models.create_transfer_request import CreateTransferRequest
from src.main.api.models.create_transfer_response import CreateTransferResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.credit_user_repay_request import CreditUserRepayRequest
from src.main.api.models.credit_user_repay_response import CreditUserRepayResponse
from src.main.api.models.credit_user_request import CreditUserRequest
from src.main.api.models.credit_user_response import CreditUserResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.transactions_response import TransactionsResponse


@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]

class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model = CreateUserRequest,
        url = "/admin/create",
        response_model = CreateUserResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model = None,
        url = "/admin/users",
        response_model = None
    )

    LOGIN_USER = EndpointConfiguration(
        request_model = LoginUserRequest,
        url = "/auth/token/login",
        response_model = LoginUserResponse
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        request_model = None,
        url = "/account/create",
        response_model = CreateAccountResponse
    )

    CREATE_DEPOSIT = EndpointConfiguration(
        request_model = CreateDepositRequest,
        url = "/account/deposit",
        response_model = CreateDepositResponse
    )

    CREATE_TRANSFER = EndpointConfiguration(
        request_model = CreateTransferRequest,
        url = "/account/transfer",
        response_model = CreateTransferResponse
    )

    TRANSACTIONS_HISTORY = EndpointConfiguration(
        request_model = None,
        url = "/account/transactions/{id}",
        response_model = TransactionsResponse
    )

    CREDIT_REQUEST = EndpointConfiguration(
        request_model = CreditUserRequest,
        url = "/credit/request",
        response_model = CreditUserResponse
    )

    CREDIT_REPAY = EndpointConfiguration(
        request_model = CreditUserRepayRequest,
        url = "/credit/repay",
        response_model = CreditUserRepayResponse
    )