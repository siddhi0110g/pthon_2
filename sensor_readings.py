import random
front=float(random.randint(1, 100))
behind=float(random.randint(1, 100))
left=float(random.randint(1, 100))
right=float(random.randint(1, 100))

if front<behind and front<left and front<right:
    print(f"nearest obstacle is in front: {front}")
elif behind<front and behind<left and behind<right:
    print(f"nearest obstacle is behind: {behind}")
elif left<front and left<behind and left<right:
    print(f"nearest obstacle is on the left: {left}")
elif right<front and right<behind and right<left:
    print(f"nearest obstacle is on the right: {right}")
else:
    print("Two or more obstacles are at the same distance.")
    