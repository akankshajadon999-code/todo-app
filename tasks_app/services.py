from .models import Users


class UserService:
    """Single Responsibility: Manage user creation and authentication in the database."""

    def create_user(self, first_name, last_name, age, email, password):
        user = Users.objects.create(
            first_name=first_name,
            last_name=last_name,
            age=age,
            email=email,
            password=password
        )
        return user

    def login_user(self, email, password):
        return Users.objects.filter(email=email, password=password).first()