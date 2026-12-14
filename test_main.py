import pytest

from main import add, divide

""" def test_get_weather():
    assert get_weather(21) == "hot" """

def test_add():
    assert add(2,5)==7, "it should be 7"
    assert add(-1,1)==0, "it should be 0"
    assert add(0,0)==0, "it should be 0"

def test_divide():
    with pytest.raises(ValueError, match="zero"):
        divide(10, 0)