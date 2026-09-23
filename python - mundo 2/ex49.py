num = int(input("De qual número você deseja saber a tabuada? "))

for i in range(1, 11):
    print(f"1 x {i} = {num*i}")
    i += 1
print("Fim")