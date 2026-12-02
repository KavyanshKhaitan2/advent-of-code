from .loader import Loader

def main():
    data = Loader(__file__).load()
    
    repeating_pattern = "roygbv" * len(data)
    
    pos = 0
    
    for waypoint in data:
        idx = repeating_pattern[pos+1:].find(waypoint)
        pos += idx +1
    
    print(pos)

if __name__ == "__main__":
    main()
