
def check_reminder(x):
    for i in range(1, 6):
        if x % i != 0:
            return False
    return True

x = 0
while True:
    x += 1
    if check_reminder(x):
        print(x)
        break
