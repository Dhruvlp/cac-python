str = "HelloHeHe"

for i in str:
    if str.count(i) == 1:
        print("First non-repeated character is : ", i)
        break
