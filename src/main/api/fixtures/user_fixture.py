import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest, UserRole


@pytest.fixture
def create_user_request(api_manager):
    def _create_user(role: UserRole = UserRole.USER):
        user_request = RandomModelGenerator.generate(CreateUserRequest, role=role)
        api_manager.admin_steps.create_user(user_request)
        return user_request

    yield _create_user
