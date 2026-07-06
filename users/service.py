from users.models import User
from users.repository import UserRepository


class UserService:


    def __init__(self):

        self.repo = UserRepository()


    def create_user(self, email):

        user = User(email)

        self.repo.add(user)

        self.send_email(user)

        return user



    def send_email(self, user):

        print(
            f"Sending email to {user.email}"
        )