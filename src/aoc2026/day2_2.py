from .loader import Loader

def main():
    data = Loader(__file__).load()

    rep = "roygbv"
    repeating_pattern = rep * len(data)

    new_data = str(sorted(data, key=lambda x: -rep.find(x)))
    
    pos = 0
    
    for waypoint in new_data:
        idx = repeating_pattern[pos+1:].find(waypoint)
        pos += idx +1
    
    print(pos+1)

if __name__ == "__main__":
    main()
