import sys

def reduce_zone_day():

    current_key = None
    total_siuntos = 0
    total_klientai = 0
    key = None

    print('Zona-Diena\tViso siuntų\tViso klientų')

    for line in sys.stdin:
        line = line.strip()

        try:
            key, values_str = line.split('\t', 1)
            siuntu_str, klientu_str = values_str.split(',', 1)
        except ValueError:
            continue

        try:
            siuntos = int(siuntu_str)
            klientai = int(klientu_str)
        except ValueError:
            continue

        if current_key == key:
            total_siuntos += siuntos
            total_klientai += klientai
        else:
            if current_key:
                zona, diena = current_key.split('-', 1)
                print('%s-%s\t\t%d\t\t%d' % (zona, diena, total_siuntos, total_klientai))
            
            current_key = key
            total_siuntos = siuntos
            total_klientai = klientai

    if current_key == key:
        zona, diena = current_key.split('-', 1)
        print('%s-%s\t\t%d\t\t%d' % (zona, diena, total_siuntos, total_klientai))

if __name__ == "__main__":
    reduce_zone_day()