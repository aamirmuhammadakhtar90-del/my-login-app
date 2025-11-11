# login.py

def login(username, password):
    if username == "user" and password == "pass":
        return "Login successful"
    else:
        return "Login failed"

# Test the login function
print(login("user", "pass"))      # should print: Login successful
print(login("user", "wrong"))     # should print: Login failed
