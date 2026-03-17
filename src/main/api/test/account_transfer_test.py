import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.account_deposit_response import AccountDepositResponse
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.models.multiple_user_data import MultipleUserData


class TestAccountTransfer:

    @pytest.mark.parametrize(
        "deposit_amount, transfer_amount",
        [
            (4000.0, 500.0),
            (4000.0, 5000.0),
            (7000.0, 10000.0),
        ]
    )
    def test_account_valid_transfer(self, api_manager: ApiManager, multiple_user_data: MultipleUserData,
                                    deposit_twice: AccountDepositResponse,
                                    deposit_amount: float,
                                    transfer_amount: float,
                                    db_session: Session):
        account_transfer_request = AccountTransferRequest(
            fromAccountId=multiple_user_data.first_account_id,
            toAccountId=multiple_user_data.second_account_id,
            amount=transfer_amount
        )
        response = api_manager.user_steps.account_valid_transfer(multiple_user_data.first_user,
                                                                 account_transfer_request)
        assert response.fromAccountId == multiple_user_data.first_account_id
        assert response.toAccountId == multiple_user_data.second_account_id
        assert response.fromAccountIdBalance == deposit_twice.balance - transfer_amount

        account_from_db = Account.get_account_by_id(db_session, response.fromAccountId)
        assert account_from_db.balance == response.fromAccountIdBalance, "Баланс не соответствует значению перевода"

    @pytest.mark.parametrize(
        "deposit_amount, transfer_amount",
        [
            (4000.0, 499.9),
            (7000.0, 10000.1),
        ]
    )
    def test_account_invalid_transfer(self, api_manager: ApiManager, multiple_user_data: MultipleUserData,
                                      deposit_twice: AccountDepositResponse,
                                      deposit_amount: float,
                                      transfer_amount: float,
                                      db_session: Session):
        account_transfer_request = AccountTransferRequest(
            fromAccountId=multiple_user_data.first_account_id,
            toAccountId=multiple_user_data.second_account_id,
            amount=transfer_amount
        )
        api_manager.user_steps.account_invalid_transfer(multiple_user_data.first_user, account_transfer_request)

    @pytest.mark.parametrize(
        "deposit_amount, transfer_amount",
        [
            (1000.0, 2000.0),
            (5000.0, 5000.1),
        ]
    )
    def test_account_unprocessable_transfer(self, api_manager: ApiManager, multiple_user_data: MultipleUserData,
                                            deposit_once: AccountDepositResponse,
                                            deposit_amount: float,
                                            transfer_amount: float,
                                            db_session: Session):
        account_transfer_request = AccountTransferRequest(
            fromAccountId=multiple_user_data.first_account_id,
            toAccountId=multiple_user_data.second_account_id,
            amount=transfer_amount
        )
        api_manager.user_steps.account_unprocessable_transfer(multiple_user_data.first_user, account_transfer_request)
