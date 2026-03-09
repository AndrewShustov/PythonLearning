from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.account_deposit_response import AccountDepositResponse
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.models.account_transfer_response import AccountTransferResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def account_valid_deposit(self, create_user_request: CreateUserRequest,
                              account_deposit_request: AccountDepositRequest) -> AccountDepositResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.ACCOUNT_REPLENISHMENT,
            ResponseSpecs.request_ok()
        ).post(account_deposit_request)
        return response

    def account_invalid_deposit(self, create_user_request: CreateUserRequest,
                                account_deposit_request: AccountDepositRequest):
        CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.ACCOUNT_REPLENISHMENT,
            ResponseSpecs.request_bad()
        ).post(account_deposit_request)

    def account_invalid_deposit_by_admin(self, account_deposit_request: AccountDepositRequest):
        CrudRequester(
            RequestSpecs.auth_headers(
                username="admin",
                password="123456"
            ),
            Endpoint.ACCOUNT_REPLENISHMENT,
            ResponseSpecs.request_forbidden()
        ).post(account_deposit_request)

    def account_valid_transfer(self, create_user_request: CreateUserRequest,
                               account_transfer_request: AccountTransferRequest) -> AccountTransferResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.ACCOUNT_TRANSFER,
            ResponseSpecs.request_ok()
        ).post(account_transfer_request)
        return response

    def account_invalid_transfer(self, create_user_request: CreateUserRequest,
                                 account_transfer_request: AccountTransferRequest):
        CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.ACCOUNT_TRANSFER,
            ResponseSpecs.request_bad()
        ).post(account_transfer_request)

    def account_unprocessable_transfer(self, create_user_request: CreateUserRequest,
                                 account_transfer_request: AccountTransferRequest):
        CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.ACCOUNT_TRANSFER,
            ResponseSpecs.request_unprocessable()
        ).post(account_transfer_request)
