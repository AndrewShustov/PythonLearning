import pytest
from sqlalchemy.orm import Session

from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account


class TestAccountTransfer:

    @pytest.mark.parametrize(
        "deposit_amount, transfer_amount",
        [
            (4000.0, 500.0),
            (4000.0, 5000.0),
            (7000.0, 10000.0),
        ]
    )
    def test_account_valid_transfer(self, api_manager, create_user_request, deposit_amount, transfer_amount,
                                    db_session: Session):
        first_user = create_user_request()
        second_user = create_user_request()
        create_first_account_response = api_manager.user_steps.create_account(first_user)
        create_second_account_response = api_manager.user_steps.create_account(second_user)
        account_deposit_request = AccountDepositRequest(
            accountId=create_first_account_response.id,
            amount=deposit_amount
        )
        api_manager.user_steps.account_valid_deposit(first_user, account_deposit_request)
        response_summary_deposit = api_manager.user_steps.account_valid_deposit(first_user,
                                                                                account_deposit_request)
        account_transfer_request = AccountTransferRequest(
            fromAccountId=create_first_account_response.id,
            toAccountId=create_second_account_response.id,
            amount=transfer_amount
        )
        response = api_manager.user_steps.account_valid_transfer(first_user, account_transfer_request)
        assert response.fromAccountId == create_first_account_response.id
        assert response.toAccountId == create_second_account_response.id
        assert response.fromAccountIdBalance == response_summary_deposit.balance - transfer_amount

        account_from_db = Account.get_account_by_id(db_session, response.fromAccountId)
        assert account_from_db.balance == response.fromAccountIdBalance, "Баланс не соответствует значению перевода"

    @pytest.mark.parametrize(
        "deposit_amount, transfer_amount",
        [
            (4000.0, 499.9),
            (7000.0, 10000.1),
        ]
    )
    def test_account_invalid_transfer(self, api_manager, create_user_request, deposit_amount, transfer_amount):
        first_user = create_user_request()
        second_user = create_user_request()
        create_first_account_response = api_manager.user_steps.create_account(first_user)
        create_second_account_response = api_manager.user_steps.create_account(second_user)
        account_deposit_request = AccountDepositRequest(
            accountId=create_first_account_response.id,
            amount=deposit_amount
        )
        api_manager.user_steps.account_valid_deposit(first_user, account_deposit_request)
        api_manager.user_steps.account_valid_deposit(first_user, account_deposit_request)
        account_transfer_request = AccountTransferRequest(
            fromAccountId=create_first_account_response.id,
            toAccountId=create_second_account_response.id,
            amount=transfer_amount
        )
        api_manager.user_steps.account_invalid_transfer(first_user, account_transfer_request)

    @pytest.mark.parametrize(
        "deposit_amount, transfer_amount",
        [
            (1000.0, 2000.0),
            (5000.0, 5000.1),
        ]
    )
    def test_account_invalid_transfer(self, api_manager, create_user_request, deposit_amount, transfer_amount):
        first_user = create_user_request()
        second_user = create_user_request()
        create_first_account_response = api_manager.user_steps.create_account(first_user)
        create_second_account_response = api_manager.user_steps.create_account(second_user)
        account_deposit_request = AccountDepositRequest(
            accountId=create_first_account_response.id,
            amount=deposit_amount
        )
        api_manager.user_steps.account_valid_deposit(first_user, account_deposit_request)
        account_transfer_request = AccountTransferRequest(
            fromAccountId=create_first_account_response.id,
            toAccountId=create_second_account_response.id,
            amount=transfer_amount
        )
        api_manager.user_steps.account_unprocessable_transfer(first_user, account_transfer_request)
