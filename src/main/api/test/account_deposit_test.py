import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest


class TestAccountDeposit:
    @pytest.mark.parametrize(
        "amount",
        [
            1000.0,
            1350.4,
            9000.0
        ]
    )
    def test_account_valid_deposit(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                                   create_account_response: CreateAccountResponse, amount: float, db_session: Session):
        account_deposit_request = AccountDepositRequest(
            accountId=create_account_response.id,
            amount=amount
        )
        response = api_manager.user_steps.account_valid_deposit(create_user_request, account_deposit_request)
        assert response.id == create_account_response.id
        assert response.balance == account_deposit_request.amount

        account_from_db = Account.get_account_by_id(db_session, response.id)
        assert account_from_db.balance == account_deposit_request.amount, "Баланс не соответствует пополненному значению"

    @pytest.mark.parametrize(
        "amount",
        [
            999.9,
            50.4,
            9000.1
        ]
    )
    def test_account_invalid_deposit(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                                     create_account_response: CreateAccountResponse, amount: float,
                                     db_session: Session):
        account_deposit_request = AccountDepositRequest(
            accountId=create_account_response.id,
            amount=amount
        )
        api_manager.user_steps.account_invalid_deposit(create_user_request, account_deposit_request)

        account_from_db = Account.get_account_by_id(db_session, create_account_response.id)
        assert account_from_db.balance == 0, "Баланс не равен 0"

    def test_account_invalid_deposit_by_admin(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                                              create_account_response: CreateAccountResponse, db_session: Session):
        account_deposit_request = AccountDepositRequest(
            accountId=create_account_response.id,
            amount=1500.0
        )
        api_manager.user_steps.account_invalid_deposit_by_admin(account_deposit_request)

        account_from_db = Account.get_account_by_id(db_session, create_account_response.id)
        assert account_from_db.balance == 0, "Баланс не равен 0"
