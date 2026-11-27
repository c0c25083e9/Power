def main():
    items = [
        {"name": "コーヒー", "amount": 300, "num": 2},
        {"name": "本", "amount": 500, "num": 1}
    ]
    print_items(items)
    sum_items(items)

def print_items(items):
    print("|商品名|金額|商品数|")
    print("|----|----|----|")
    for item in items:
        name = item["name"]
        num = item["num"]
        amount = item["amount"]
        print(f"|{name}|{amount}|{num}|")

def sum_items(items):
    print("合計金額")
    for item in items:
        name = item["name"]
        num = item["num"]
        amount = item["amount"]
        print(f"{name}: {num * amount}円")

if __name__ == "__main__":
    main()