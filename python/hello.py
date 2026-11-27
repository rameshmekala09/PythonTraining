import hashlib
import sys
import json
import os
import threading

print("Hello World")
name='Ramesh'
exp=20

print("Name:", name)
print("Experience:", exp)
print("Hello, World!")


print(sys.version)

if 5 > 2:
    print("5 is greater than 2")


data = "Hello Python"
result = hashlib.sha256(data.encode())
print(result.hexdigest())

data = {
    "database": "PostgreSQL",
    "port": 5432
}
result = json.dumps(data, indent=4)
print(result)



print(os.getcwd())

print(os.environ.get("PATH"))


def task():
    print("Thread is running")

t = threading.Thread(target=task)

t.start()
t.join()