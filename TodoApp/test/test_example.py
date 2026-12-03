import pytest

def test_equal_or_not_equal():
    assert 1 != 3
    assert 1 == 1
    
def test_isinstance():
    assert isinstance('this is a string', str)
    assert not isinstance('10', int)
    
def test_boolean():
    validated = True
    assert validated
    assert ('hello' == 'world') is False
    
def test_type():
    assert type('hello') is str
    assert type('world') is not int
    assert type(10.5) == float
    
def test_greater_and_less_than():
    assert 5 > 3
    assert 3 < 5
    assert 5 >= 5
    assert 3 <= 5
    
def test_list():
    num_list = [1, 2, 3, 4, 5]
    any_list = [False, False]
    assert 1 in num_list
    assert 7 not in num_list
    assert len(num_list) == 5
    assert all(num_list)
    assert not any(any_list)
    
class Student:
    def __init__(self, first_name: str, last_name: str, major: str, years: int):
        self.first_name = first_name
        self.last_name = last_name
        self.major = major
        self.years = years

@pytest.fixture
def student():
    return Student('John', 'Doe', 'Computer Science', 3)

def test_student(student):
    assert student.first_name == 'John', 'First name should be John'
    assert student.last_name == 'Doe', 'Last name should be Doe'
    assert student.major == 'Computer Science'
    assert student.years == 3