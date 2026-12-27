import time

TTL = 3600

def make_session(user, now):
    expires = now + TTL
    return {"user": user, "expires": expires}


# still logged in?
def is_valid(session, now):
    if now is None:
        now = time.time()
    return session["expires"] < now
