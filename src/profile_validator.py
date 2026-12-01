from dataclasses import dataclass
from typing import Optional


@dataclass
class Settings:
    notifications: Optional[bool] = None


@dataclass
class Profile:
    id: int
    username: str
    settings: Optional[Settings] = None


user_a = Profile(
    id=1,
    username="amina",
    settings=Settings(notifications=True),
)

user_b = Profile(
    id=2,
    username="brian",
)

user_c = Profile(
    id=3,
    username="chebet",
    settings=Settings(),
)


def is_notified(user: Profile) -> bool:
    if user.settings is not None:
        return user.settings.notifications or False

    return False


print(is_notified(user_a))
print(is_notified(user_b))
print(is_notified(user_c))