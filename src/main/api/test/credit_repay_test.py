import pytest
from sqlalchemy.orm import Session

from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_response import CreditResponse


class TestCreditRepay:

    @pytest.mark.parametrize(
        "credit_amount, repay_amount",
        [
            (5000.0, 5000.0),
            (10000.0, 10000.0)
        ]
    )
    def test_credit_valid_repay(self, api_manager, create_credit_response, credit_amount: float, repay_amount: float,
                                db_session: Session):
        user, account, credit = create_credit_response
        credit_repay_request = CreditRepayRequest(
            creditId=credit.creditId,
            accountId=account.id,
            amount=repay_amount
        )
        credit_repay_response = api_manager.credit_steps.credit_valid_repay(user, credit_repay_request)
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
    def test_credit_invalid_repay(self, api_manager, create_credit_response: tuple[
        CreateUserRequest, CreateAccountResponse, CreditResponse], credit_amount: float, repay_amount: float,
                                  db_session: Session):
        user, account, credit = create_credit_response
        credit_repay_request = CreditRepayRequest(
            creditId=credit.creditId,
            accountId=account.id,
            amount=repay_amount
        )
        api_manager.credit_steps.credit_invalid_repay(user, credit_repay_request)
