def main():
    x = int(input("What's x ?"))
    y = int(input("What's y ?"))
    print(f" Compare two numbers {compare(x, y)}")

def compare(x, y):
    if x < y :
        return "x is less than y"
    elif x > y :
        return "x is greater than y"
    else:
        return "x is equal to y"

main()