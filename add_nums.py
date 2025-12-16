import sys

def add_nums(args):
    total=0  
    for num in args:
        total+=int(num)
    return total

def main():
    result = add_nums(sys.argv[1:])
    print(result)

if __name__ == "__main__":
	main()
