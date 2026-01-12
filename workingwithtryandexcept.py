try:
    n = int(input("What's n ? "))
    print(f"n is {n}")
except ValueError:
    print("Invalid input. Please enter an integer.")

    """
    except has multiple uses common uses are
    IOError: if the file can't be opened
    KeyboardInterrupt: when an unrequired key is pressed by the user
    ValueError: when the built-in function receives a wrong argument
    EOFError: if End-Of-File is hit without reading any data
    ImportError: if it is unable to find the module
    and many more
    """