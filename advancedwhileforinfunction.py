def main():
    n = get_number()
    hello(n)

def get_number():
    while True:
        n = int(input("What's n ? "))
        if n > 0:
            return n

def hello(n):
    for _ in range(n):
        print("hello")

main()