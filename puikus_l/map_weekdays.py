import sys

def map_zone_day():

    data = sys.stdin.read()
    records = data.strip().replace('}}{{', '}\n{').split('\n')

    for record in records:
        if not record:
            continue

        clean_record = record.strip('{}')
        pairs = clean_record.split('}{')

        zona = None
        diena = None
        siuntu_skaicius = '0'
        klientu_skaicius = '0'

        for pair in pairs:
            if pair.startswith('geografine zona='):
                zona = pair.split('=')[1]
            elif pair.startswith('sustojimo savaites diena='):
                diena = pair.split('=')[1]
            elif pair.startswith('siuntu skaicius='):
                siuntu_skaicius = pair.split('=')[1]
            elif pair.startswith('Sustojimo klientu skaicius='):
                klientu_skaicius = pair.split('=')[1]

        if diena:
            if not zona:
                zona = 'Nenurodyta'
            
            composite_key = '%s-%s' % (zona, diena)
            composite_value = '%s,%s' % (siuntu_skaicius, klientu_skaicius)
            
            print('%s\t%s' % (composite_key, composite_value))
if __name__ == "__main__":
    map_zone_day()