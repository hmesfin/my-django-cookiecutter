from {{ cookiecutter.project_slug }}.users.models import User


def test_user_str(user: User):
    assert str(user) == user.email
