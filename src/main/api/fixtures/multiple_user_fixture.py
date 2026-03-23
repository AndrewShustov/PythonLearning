import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import UserRole, CreateUserRequest
from src.main.api.models.multiple_user_data import MultipleUserData


@pytest.fixture
def multiple_user_data(api_manager, create_user_data):
    first_user = create_user_data()
    second_user = create_user_data()

    first_account = api_manager.user_steps.create_account(first_user)
    second_account = api_manager.user_steps.create_account(second_user)

    return MultipleUserData(
        first_user=first_user,
        second_user=second_user,
        first_account_id=first_account.id,
        second_account_id=second_account.id
    )


@pytest.fixture
def create_user_data(api_manager: ApiManager):
    def _create_user(role: UserRole = UserRole.USER):
        user_request = RandomModelGenerator.generate(CreateUserRequest, role=role)
        api_manager.admin_steps.create_user(user_request)
        return user_request

    yield _create_user
