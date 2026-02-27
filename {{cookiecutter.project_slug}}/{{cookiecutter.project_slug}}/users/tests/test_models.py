from {{ cookiecutter.project_slug }}.users.models import User


def test_user_str(user: User):
    {%- if cookiecutter.username_type == "email" %}
    assert str(user) == user.email
    {%- else %}
    assert str(user) == user.username
    {%- endif %}
