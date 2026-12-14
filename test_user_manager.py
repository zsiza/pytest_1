import pytest
from user_manager import UserManager

@pytest.fixture
def user_manager():
    return UserManager()

def test_add_user(user_manager):
    assert user_manager.add_user("iza", "iza@email.com") == True
    assert user_manager.get_user("iza") == "iza@email.com"

def test_add_duplicate_user(user_manager):
    user_manager.add_user("iza", "iza@email.com")
    with pytest.raises(ValueError):
        user_manager.add_user("iza", "masik@ggmail.com")