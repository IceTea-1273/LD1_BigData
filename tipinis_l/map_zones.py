import sys

def map_stops_by_zone():
    data = sys.stdin.read()
    records = data.strip().replace('}}{{', '}\n{').split('\n')

    for record in records:
        if not record:
            continue

        clean_record = record.strip('{}')
        pairs = clean_record.split('}{')

        marsruto_nr = None
        geografine_zona = None

        for pair in pairs:
            if pair.startswith('marsrutas='):
                marsruto_nr = pair.split('=')[1]
            elif pair.startswith('geografine zona='):
                geografine_zona = pair.split('=')[1]

        if marsruto_nr:
            if not geografine_zona:
                geografine_zona = 'Nenurodyta'
            
            composite_key = '%s-%s' % (marsruto_nr, geografine_zona)
            print('%s\t%s' % (composite_key, 1))

if __name__ == "__main__":
    map_stops_by_zone()