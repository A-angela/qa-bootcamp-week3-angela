# Import the code to be tested
# from python_basics.main import get_weather, add, divide
import pytest

# def test_get_weather():
#     assert get_weather(21) == "hot"

# def test_add():
#     assert add(2,3) == 5, "2 + 3 should be 5"
#     assert add(-1,1) == 0, "-1 + 1 should be 0"
#     assert add(0,0) == 0, "0 + 0 should be 0"

# def test_divide():
#     with pytest.raises(ValueError, match="Cannot divide by zero"):
#         divide(10, 0)

from python_basics.main import UserManager, is_prime

@pytest.fixture
def user_manager():
    # Creates a fresh instance of UserManager before each test
    return UserManager()

def test_add_user(user_manager):
    assert user_manager.add_user("john_doe", "john@example.com") == True
    assert user_manager.get_user("john_doe") == "john@example.com"

def test_add_duplicate_user(user_manager):
    user_manager.add_user("john_doe", "john@example.com")
    with pytest.raises(ValueError): #match="User already exists"):
        user_manager.add_user("john_doe", "john2@example.com")

@pytest.mark.parametrize("n, expected", [
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (16, False),
    (17, True),
])
def test_is_prime(n, expected):
    assert is_prime(n) == expected
    
