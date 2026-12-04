from classes import *

def main():
    c1 = Carteira(100)
    c2 = Carteira(200)

    print(c1 == c2)  # False, since they are different instances



if __name__ == '__main__':
    main()