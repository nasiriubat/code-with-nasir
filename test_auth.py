from auth import make_session, is_valid


def test_fresh_session_is_valid():
    s = make_session("nasir", now=0)
    assert is_valid(s, now=10)


def test_old_session_expires():
    s = make_session("nasir", now=0)
    assert not is_valid(s, now=4000)


def test_user_is_kept():
    assert make_session("nasir", now=0)["user"] == "nasir"
