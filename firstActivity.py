shopList = []

print("---------------------")
print("----Shopping List----")
print("---------------------")

lName = ""
while lName != "done":
    lName = input("Enter Shopping List: ")
    if lName.lower() != "done":
        shopList.append(lName)

print("\n---Your Shopping List---")
for x in range(len(shopList)):
    print(f"{x + 1}. {shopList[x]}")


