import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_user_request import UserRole
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_request import CreditRequest


class TestCreditRepay:

    @pytest.mark.parametrize(
        "credit_amount, repay_amount",
        [
            (5000.0, 5000.0),
            (10000.0, 10000.0)
        ]
    )
    def test_credit_valid_repay(self, api_manager, create_user_request, credit_amount, repay_amount,
                                db_session: Session):
        credit_user = create_user_request(role=UserRole.CREDIT)
        account_response = api_manager.user_steps.create_account(credit_user)
        credit_request = CreditRequest(
            accountId=account_response.id,
            amount=credit_amount,
            termMonths=12
        )
        credit_response = api_manager.credit_steps.create_valid_credit(credit_user, credit_request)

        credit_repay_request = CreditRepayRequest(
            creditId=credit_response.creditId,
            accountId=account_response.id,
            amount=repay_amount
        )
        credit_repay_response = api_manager.credit_steps.credit_valid_repay(credit_user, credit_repay_request)
        assert credit_repay_response.creditId == credit_repay_request.creditId
        assert credit_repay_response.amountDeposited == repay_amount

        credit_from_db = Credit.get_credit_by_id(db_session, credit_repay_response.creditId)
        assert credit_from_db.balance == 0, "Кредит не погашен"

    @pytest.mark.parametrize(
        "credit_amount, repay_amount",
        [
            (5000.0, 4000.0),
            (10000.0, 11000.0)
        ]
    )
    def test_credit_invalid_repay(self, api_manager: ApiManager, create_user_request, credit_amount, repay_amount):
        credit_user = create_user_request(role=UserRole.CREDIT)
        account_response = api_manager.user_steps.create_account(credit_user)
        credit_request = CreditRequest(
            accountId=account_response.id,
            amount=credit_amount,
            termMonths=12
        )
        credit_response = api_manager.credit_steps.create_valid_credit(credit_user, credit_request)

        credit_repay_request = CreditRepayRequest(
            creditId=credit_response.creditId,
            accountId=account_response.id,
            amount=repay_amount
        )
        api_manager.credit_steps.credit_invalid_repay(credit_user, credit_repay_request)
