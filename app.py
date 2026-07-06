from users.service import UserService
from payments.service import PaymentService
from utils.logger import Logger


logger = Logger()

user_service = UserService()
payment_service = PaymentService()


def create_user_flow():
    user = user_service.create_user(
        "john@example.com"
    )

    payment_service.charge(
        user,
        100
    )

    logger.info(
        "User created"
    )


if __name__ == "__main__":
    create_user_flow()