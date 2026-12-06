import requests
import pytest

@pytest.mark.api
class TestTransferUser:
    def test_transfer_user(self):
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

        create_user_response_1 = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "UserT1",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER"
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert create_user_response_1.status_code == 200

        create_user_response_2 = requests.post(
            url="http://localhost:4111/api/admin/create",
            json={
                "username": "UserT2",
                "password": "Pas!sw0rd",
                "role": "ROLE_USER"
            },
        headers = {
            "accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }
        )

        assert create_user_response_2.status_code == 200

        login_user_response_1 = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "UserT1",
                "password": "Pas!sw0rd"
            }
        )

        assert login_user_response_1.status_code == 200
        token_user_1 = login_user_response_1.json().get("token")

        create_account_responce_1 = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {token_user_1}"
            }
        )

        assert create_account_responce_1.status_code == 201
        assert create_account_responce_1.json().get("balance") == 0

        account_id_1 = create_account_responce_1.json().get("id")

        account_deposit_responce_1 = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": account_id_1,
                "amount": 1000.5
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json",
                "Authorization": f"Bearer {token_user_1}"
            }
        )

        assert account_deposit_responce_1.status_code == 200



        login_user_response_2 = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json={
                "username": "UserT2",
                "password": "Pas!sw0rd"
            }
        )

        assert login_user_response_2.status_code == 200
        token_user_2 = login_user_response_2.json().get("token")

        create_account_responce_2 = requests.post(
            url="http://localhost:4111/api/account/create",
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {token_user_2}"
            }
        )

        assert create_account_responce_2.status_code == 201
        assert create_account_responce_2.json().get("balance") == 0

        account_id_2 = create_account_responce_2.json().get("id")

        account_deposit_responce_2 = requests.post(
            url="http://localhost:4111/api/account/deposit",
            json={
                "accountId": account_id_2,
                "amount": 1000.5
            },
            headers={
                "Content-Type": "application/json",
                "accept": "application/json",
                "Authorization": f"Bearer {token_user_2}"
            }
        )

        assert account_deposit_responce_2.status_code == 200


        account_transfer_responce = requests.post(
            url="http://localhost:4111/api/account/transfer",
            json={
                "fromAccountId": account_id_2,
                "toAccountId": account_id_1,
                "amount": 500.75
            },
            headers={
                "accept": "application/json",
                "Authorization": f"Bearer {token_user_2}",
                "Content-Type": "application/json"
            }
        )

        assert account_transfer_responce.status_code == 200