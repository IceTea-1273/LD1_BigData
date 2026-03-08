import sys

def get_weight_from_line(line):
    try:
        parts = line.strip().split() 
        weight = float(parts[2])
        return weight
    except (IndexError, ValueError):
        return 0.0

def sort_final_output():
    lines = sys.stdin.readlines()
    non_empty_lines = [line for line in lines if line.strip()]
    non_empty_lines.sort(key=get_weight_from_line, reverse=True)

    print('Marsruto Nr\tSiuntų suma\tSvorio suma (kg)')

    for line in non_empty_lines:
        parts = line.strip().split()
        if len(parts) >= 3:
            print('%s\t%s\t%s' % (parts[0], parts[1], parts[2]))
        
if __name__ == "__main__":
    sort_final_output()