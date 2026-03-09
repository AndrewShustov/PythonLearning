import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account


class TestAccountDeposit:
    @pytest.mark.parametrize(
        "amount",
        [
            1000.0,
            1350.4,
            9000.0
        ]
    )
    def test_account_valid_deposit(self, api_manager, create_user_request, amount, db_session: Session):
        user = create_user_request()
        create_account_response = api_manager.user_steps.create_account(user)
        account_deposit_request = AccountDepositRequest(
            accountId=create_account_response.id,
            amount=amount
        )
        response = api_manager.user_steps.account_valid_deposit(user, account_deposit_request)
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
    def test_account_invalid_deposit(self, api_manager: ApiManager, create_user_request, amount, db_session: Session):
        user = create_user_request()
        create_account_response = api_manager.user_steps.create_account(user)
        account_deposit_request = AccountDepositRequest(
            accountId=create_account_response.id,
            amount=amount
        )
        api_manager.user_steps.account_invalid_deposit(user, account_deposit_request)

        account_from_db = Account.get_account_by_id(db_session, create_account_response.id)
        assert account_from_db.balance == 0, "Баланс не равен 0"

    def test_account_invalid_deposit_by_admin(self, api_manager: ApiManager, create_user_request, db_session: Session):
        user = create_user_request()
        create_account_response = api_manager.user_steps.create_account(user)
        account_deposit_request = AccountDepositRequest(
            accountId=create_account_response.id,
            amount=1500.0
        )
        api_manager.user_steps.account_invalid_deposit_by_admin(account_deposit_request)

        account_from_db = Account.get_account_by_id(db_session, create_account_response.id)
        assert account_from_db.balance == 0, "Баланс не равен 0"
