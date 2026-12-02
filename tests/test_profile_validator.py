import pytest
from src.profile_validator import is_notified, Profile, Settings

@pytest.mark.parametrize(
    "user, expected_result",
    [
        pytest.param(
            Profile(
                id=1,
                username="amina",
                settings=Settings(notifications=True),
            ),
            True,
            id="notifications-enabled",
        ),
        pytest.param(
            Profile(
                id=1,
                username="amina",
                settings=Settings(notifications=False),
            ),
            False,
            id="notifications-disabled",
        ),
        pytest.param(
            Profile(
                id=2,
                username="brian",
                settings=None,
            ),
            False,
            id="no-settings",
        ),
        pytest.param(
            Profile(
                id=3,
                username="chebet",
                settings=Settings(notifications=None),
            ),
            False,
            id="notifications-none",
        ),
        pytest.param(
            Profile(
                id=4,
                username="david",
                settings=Settings(),
            ),
            False,
            id="empty-settings",
        ),
    ],
)
def test_is_notified(user, expected_result):
    assert is_notified(user) is expected_result