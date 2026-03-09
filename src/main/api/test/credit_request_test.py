import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.create_user_request import UserRole
from src.main.api.models.credit_request import CreditRequest


class TestCreditRequest:
    @pytest.mark.parametrize(
        "deposit_amount, credit_amount",
        [
            (4000.0, 5000.0),
            (4000.0, 10000.0),
            (4000.0, 15000.0)
        ]
    )
    def test_credit_valid_request(self, api_manager: ApiManager, create_user_request, deposit_amount, credit_amount,
                                  db_session: Session):
        credit_user = create_user_request(role=UserRole.CREDIT)
        account_response = api_manager.user_steps.create_account(credit_user)
        account_deposit_request = AccountDepositRequest(
            accountId=account_response.id,
            amount=deposit_amount
        )
        api_manager.user_steps.account_valid_deposit(credit_user, account_deposit_request)
        credit_request = CreditRequest(
            accountId=account_response.id,
            amount=credit_amount,
            termMonths=12
        )
        response = api_manager.credit_steps.create_valid_credit(credit_user, credit_request)
        assert response.id == account_response.id
        assert response.amount == credit_request.amount
        assert response.termMonths == credit_request.termMonths
        assert response.balance == deposit_amount + credit_amount

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.id == response.creditId, "Кредит не одобрен"
        assert credit_from_db.amount == response.amount, "Сумма кредита некорректна"

    @pytest.mark.parametrize(
        "deposit_amount, credit_amount",
        [
            (4000.0, 4999.9),
            (4000.0, 15000.1)
        ]
    )
    def test_credit_invalid_request(self, api_manager: ApiManager, create_user_request, deposit_amount, credit_amount):
        credit_user = create_user_request(role=UserRole.CREDIT)
        account_response = api_manager.user_steps.create_account(credit_user)
        account_deposit_request = AccountDepositRequest(
            accountId=account_response.id,
            amount=deposit_amount
        )
        api_manager.user_steps.account_valid_deposit(credit_user, account_deposit_request)
        credit_request = CreditRequest(
            accountId=account_response.id + 10,
            amount=credit_amount,
            termMonths=12
        )
        api_manager.credit_steps.create_invalid_credit(credit_user, credit_request)

    def test_credit_invalid_request_when_account_not_found(self, api_manager: ApiManager, create_user_request):
        credit_user = create_user_request(role=UserRole.CREDIT)
        account_response = api_manager.user_steps.create_account(credit_user)
        credit_request = CreditRequest(
            accountId=account_response.id + 10,
            amount=7000.0,
            termMonths=12
        )
        api_manager.credit_steps.create_invalid_credit_when_account_not_found(credit_user, credit_request)

    def test_credit_invalid_request_when_credit_is_active(self, api_manager: ApiManager, create_user_request):
        credit_user = create_user_request(role=UserRole.CREDIT)
        account_response = api_manager.user_steps.create_account(credit_user)
        credit_request = CreditRequest(
            accountId=account_response.id,
            amount=7000.0,
            termMonths=12
        )
        api_manager.credit_steps.create_valid_credit(credit_user, credit_request)
        api_manager.credit_steps.create_invalid_credit_when_account_not_found(credit_user, credit_request)
