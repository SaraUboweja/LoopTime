def myfunction(n):
    for i in range(0, n + 1):
        print("First Loop")
    j = 1
    while j <= n + 1:
        print("Second Loop", j)
        j = j * 2
    for i in range(0, 100):
        print("Third loop")
n = 16
print("For n =", n)
print("First loop runs:", n + 1, "times")
print("Second loop runs:", int(__import__('math').log2(n + 1)) + 1, "times")
print("Third loop runs: 100 times")

