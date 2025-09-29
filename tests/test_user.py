from library.models import User

def test_user_creation():
    u = User("u1", "Reza", "reza@example.com")
    assert u.name == "Reza"
    assert u.email == "reza@example.com"
