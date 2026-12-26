from analyzer import find_category

tests = [
    "I want my refund",
    "My internet bill is wrong",
    "My recharge is not working",
    "I live near the border",
    "My payment failed",
]

for complaint in tests:
    print(complaint, "->", find_category(complaint))
    