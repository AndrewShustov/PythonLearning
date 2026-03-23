from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_user_request import CreateUserRequest


class MultipleUserData(BaseModel):
    first_user: CreateUserRequest
    second_user: CreateUserRequest
    first_account_id: int
    second_account_id: int
