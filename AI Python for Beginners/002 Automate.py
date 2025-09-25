friendList = ["Alice", "Bob", "Charlie", "David"]
print(f"My friends are: {', '.join(friendList)}")
print(type(friendList))
print(len(friendList))

print(friendList[0])  # First friend
print(friendList[1])  # Second friend
print(friendList[2])  # Third friend
print(friendList[3])  # Fourth friend

friendList.append("Eve")
print(friendList)
print(friendList[4])  # Fifth friend

friendList.remove("Charlie")
print(friendList)

for friend in friendList:
    print(friend)


iceCreamList = ["Vanilla", "Chocolate", "Strawberry", "Mint"]
iceCreamListPrices = {
    "Vanilla": 1.5,
    "Chocolate": 1.75,
    "Strawberry": 1.6,
    "Mint": 1.8
}
iceCreamListDescription = {
    "Vanilla": "Classic vanilla flavor",
    "Chocolate": "Rich chocolate flavor",
    "Strawberry": "Fresh strawberry flavor",
    "Mint": "Cool mint flavor"
}

iceCreamList["Chocolate"] = "Dark Chocolate"
print(f"My favorite ice cream is {iceCreamList[1]}")
print(f"It costs ${iceCreamListPrices[iceCreamList[1]]} and is described as: {iceCreamListDescription[iceCreamList[1]]}")

for flavor in iceCreamList:
    print(f"{flavor}: ${iceCreamListPrices[flavor]} - {iceCreamListDescription[flavor]}")


multipleTypesList = ["Alice", 30, True, 5.9]
multipleTypesDictionary = {
    "name": "Alice",
    "age": 30,
    "is_student": True,
    "height": 5.9,
    "favorite_ice_creams": ["Vanilla", "Chocolate"]
}