#customer order summary problem(list,tuple,dictionary,function)
def summarize_order(orders):
    summary = {}
    for customer, item, price in orders:
        count, total = summary.get(customer, (0, 0))
        summary[customer] = (count + 1, price + total)
    return summary

orders = (
    ["Anu", "laptop", 55000],
    ["Nithish", "mouse", 860],
    ["Kanmani", "bag", 1000],
    ["Anu", "lipstick", 400]
)

print(summarize_order(orders))

