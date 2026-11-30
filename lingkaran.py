import math

def luas(r):
    return math.pi * r * r

def keliling(r):
    return 2 * math.pi * r 

if __name__ == "__main__":
    print("Luas:", round(luas(14), 2))
    print("Keliling:", round(keliling(14), 2))
