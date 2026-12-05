import requests
import pytest

@pytest.mark.api
class TestCreditRequestUser:
    def test_credit_request_user(self):
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "admin",
                "password": "123456"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
            }
        )

        assert login_admin_response.status_code == 200
        token = login_admin_response.json().get("token")



        create_user_response = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "borrower1",
                "password": "Pas!sw0rd",
                "role": "ROLE_CREDIT_SECRET"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response.status_code == 200



        login_user_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "borrower1",
                "password": "Pas!sw0rd"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
            }
        )

        assert login_user_response.status_code == 200
        token_user = login_user_response.json().get("token")



        create_account_response = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {token_user}"
            }
        )

        assert create_account_response.status_code == 201
        assert create_account_response.json().get("balance") == 0
        account_id = create_account_response.json().get("id")

        account_deposit_response = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": account_id,
                "amount": 1100
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token_user}"
            }
        )

        assert account_deposit_response.status_code == 200


        credit_request_user_response = requests.post(
            url="http://localhost:4111/api/credit/request",
            json={
                "accountId": account_id,
                "amount": 10000,
                "termMonths": 12
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token_user}"
            }
        )

        assert credit_request_user_response.status_code == 201
        credit_id = credit_request_user_response.json().get("creditId")



        print("МОЙ ТОКЕН ПОЛЬЗОВАТЕЛЯ:", token_user)

        credit_repay_response = requests.post(
            url="http://localhost:4111/api/credit/repay",
            json={
                "creditId": credit_id,
                "accountId": account_id,
                "amount": 10000
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token_user}"
            }
        )

        assert credit_repay_response.status_code == 200