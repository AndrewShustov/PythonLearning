import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.account_deposit_response import AccountDepositResponse
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest, UserRole
from src.main.api.models.multiple_user_data import MultipleUserData


@pytest.fixture
def create_account_response(api_manager: ApiManager, create_user_request: CreateUserRequest):
    return api_manager.user_steps.create_account(create_user_request)


@pytest.fixture
def deposit_once(api_manager: ApiManager, multiple_user_data: MultipleUserData,
                 deposit_amount: float) -> AccountDepositResponse:
    deposit_request = AccountDepositRequest(
        accountId=multiple_user_data.first_account_id,
        amount=deposit_amount
    )
    return api_manager.user_steps.account_valid_deposit(
        multiple_user_data.first_user,
        deposit_request
    )


@pytest.fixture
def deposit_twice(api_manager: ApiManager, multiple_user_data: MultipleUserData,
                  deposit_amount: float) -> AccountDepositResponse:
    deposit_request = AccountDepositRequest(
        accountId=multiple_user_data.first_account_id,
        amount=deposit_amount
    )
    api_manager.user_steps.account_valid_deposit(
        multiple_user_data.first_user,
        deposit_request
    )

    response_summary_deposit = api_manager.user_steps.account_valid_deposit(
        multiple_user_data.first_user,
        deposit_request
    )
    return response_summary_deposit


@pytest.fixture
def account_for_credit_user(api_manager: ApiManager, deposit_amount: float) -> tuple[
    CreateUserRequest, CreateAccountResponse]:
    user = RandomModelGenerator.generate(CreateUserRequest, role=UserRole.CREDIT)
    api_manager.admin_steps.create_user(user)

    account = api_manager.user_steps.create_account(user)

    deposit_request = AccountDepositRequest(
        accountId=account.id,
        amount=deposit_amount
    )
    api_manager.user_steps.account_valid_deposit(user, deposit_request)
    return user, account


@pytest.fixture
def account_for_credit_user_without_deposit(api_manager: ApiManager) -> tuple[CreateUserRequest, CreateAccountResponse]:
    user = RandomModelGenerator.generate(CreateUserRequest, role=UserRole.CREDIT)
    api_manager.admin_steps.create_user(user)

    account = api_manager.user_steps.create_account(user)
    return user, account
