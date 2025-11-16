T = int(input())
for i in range(T):
    s = input()
    if s == s[::-1]:
        print(1)
    else:
        print(0)