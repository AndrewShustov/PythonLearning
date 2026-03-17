import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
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
    def test_credit_valid_request(self,
                                  api_manager: ApiManager,
                                  account_for_credit_user: tuple[
                                      CreateUserRequest, CreateAccountResponse],
                                  deposit_amount: float,
                                  credit_amount: float,
                                  db_session: Session):
        user, account = account_for_credit_user
        credit_request = CreditRequest(
            accountId=account.id,
            amount=credit_amount,
            termMonths=12
        )
        response = api_manager.credit_steps.create_valid_credit(user, credit_request)
        assert response.id == account.id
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
    def test_credit_invalid_request(self, api_manager: ApiManager,
                                    account_for_credit_user: tuple[
                                        CreateUserRequest, CreateAccountResponse],
                                    deposit_amount: float,
                                    credit_amount: float,
                                    db_session: Session):
        user, account = account_for_credit_user
        credit_request = CreditRequest(
            accountId=account.id + 10,
            amount=credit_amount,
            termMonths=12
        )
        api_manager.credit_steps.create_invalid_credit(user, credit_request)

    def test_credit_invalid_request_when_account_not_found(self, api_manager: ApiManager,
                                                           account_for_credit_user_without_deposit: tuple[
                                                               CreateUserRequest, CreateAccountResponse]):
        user, account = account_for_credit_user_without_deposit
        credit_request = CreditRequest(
            accountId=account.id + 10,
            amount=7000.0,
            termMonths=12
        )
        api_manager.credit_steps.create_invalid_credit_when_account_not_found(user, credit_request)

    def test_credit_invalid_request_when_credit_is_active(self, api_manager: ApiManager,
                                                          account_for_credit_user_without_deposit: tuple[
                                                              CreateUserRequest, CreateAccountResponse]):
        user, account = account_for_credit_user_without_deposit
        credit_request = CreditRequest(
            accountId=account.id,
            amount=7000.0,
            termMonths=12
        )
        api_manager.credit_steps.create_valid_credit(user, credit_request)
        api_manager.credit_steps.create_invalid_credit_when_account_not_found(user, credit_request)
