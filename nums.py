nums = [11,15,2,7]
target = 9
lisp = []
for i in nums:
    x = i
    k = 0
    for y in nums:
        k = k+1
        if x + y == target:
            lisp.append(x)
            break
print(lisp)
print(k)
            