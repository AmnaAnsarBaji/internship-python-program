import secrets
import string
cgars =string.ascii_letters + string.digits + "@#$%^&*()"
password =''.join(secrets.choice(chas)for _ in range(20)
print("secure password:", password)