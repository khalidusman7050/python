import json

# some json
x ='{"name": "John", "age": 30, "city": "New York"}'
# parse x:
y = json.loads(x)

# the reslult is a Python dictionary:
print(y["age"])
print(y["name"])