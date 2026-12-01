from .loader import Loader

def main():
    data = Loader(__file__).load().splitlines()
    data = [int(x) for x in data]
    frequency = {}
    
    for ln in data:
        frequency.setdefault(ln, 0)
        frequency[ln] += 1
    
    x = sorted(frequency.items(), key=lambda x: -x[1])
    a, b, c = x[0][0], x[1][0], x[2][0]
    print(a, b, c)
    print(a*b*c)

if __name__ == "__main__":
    main()
