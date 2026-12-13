factor = None
def test():
    x = int(input("hello enter anything: ")) 
    if x == 1:
        return True
    elif x == 2:
        return False
    
def butt():
    return "hi"

def main():
    print("hi")
    while test():
        butt()
    print("Program closed")
    
if __name__ == "__main__":
    main()