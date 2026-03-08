import sys

def pivot_reducer():
    current_route = None
    zone_counts = {}
    
    ZONES = ['Nenurodyta','Z1', 'Z2', 'Z3']

    print('Marsruto Nr\t Sustojimai nenurodytoj zonoj\tSustojimai Z1\tSustojimai Z2\tSustojimai Z3')

    for line in sys.stdin:
        line = line.strip()
        
        try:
            key, count = line.split('\t', 1)
            route, zone = key.split('-', 1)
            count = int(count)
        except ValueError:
            continue

        if current_route and current_route != route:
            output = [current_route]
            for z in ZONES:
                output.append(str(zone_counts.get(z, 0))) 
            
            print('\t'.join(output))
            zone_counts = {}

        current_route = route
        zone_counts[zone] = zone_counts.get(zone, 0) + count

    if current_route:
        output = [current_route]
        for z in ZONES:
            output.append(str(zone_counts.get(z, 0)))
        print('\t'.join(output))

if __name__ == "__main__":
    pivot_reducer()