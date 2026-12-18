items = ["pencil", "notebook", "eraser"]
in_stock = [item for item in items if item != "eraser"]
print(in_stock)

# dictionary comprehension
stock_counts = [12, 0]
inventory = {item: count for item, count in zip(items, stock_counts)}
print(inventory)

prices = [40, 5, 10]
marked_up = list(map(lambda p: p + 2, prices))
print(marked_up)

items = ["pencil", "eraser"]
stock_counts = [12, 0]
paired = list(zip(items, stock_counts))
print(paired)
print("Paired items and stock counts:", paired)
exit()