import random

import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.credit_response import CreditResponse


@pytest.fixture
def create_credit_response(api_manager: ApiManager, account_for_credit_user_without_deposit,
                           credit_amount: float) -> tuple[
    CreateUserRequest, CreateAccountResponse, CreditResponse]:
    user, account = account_for_credit_user_without_deposit
    credit_request = CreditRequest(
        accountId=account.id,
        amount=credit_amount,
        termMonths=random.randint(1, 12)
    )
    credit = api_manager.credit_steps.create_valid_credit(user, credit_request)
    return user, account, credit
