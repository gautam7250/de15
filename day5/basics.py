name = "Gautam"                      # str: text
amount = 50                          # int: whole number
orders = [50, 70, 20]                # list: ordered values
customer = {"id": 1, "city": "Berlin"}  # dict: key and value

print(name, amount, customer["city"])   # show values

for value in orders:                 # repeat for each item
    if value > 30:                   # condition
        print("big order:", value)

def total(values):                   # function: reusable code
    return sum(values)

print("total:", total(orders))

try:                                 # try risky code
    int("abc")
except ValueError as error:          # handle the error
    print("bad number:", error)

class Order:                         # class: a blueprint
    def __init__(self, order_id, amount):  # runs when an object is created
        self.order_id = order_id
        self.amount = amount

    def is_big(self):                # method: a function in a class
        return self.amount > 30

order = Order(101, 50)               # object made from the class
print(order.is_big())
