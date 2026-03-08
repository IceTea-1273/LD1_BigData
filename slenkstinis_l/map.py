#!/usr/bin/env python
import sys

def run_mapper():
    data = sys.stdin.read()
    records = data.strip().replace('}}{{', '}\n{').split('\n')

    for record in records:
        if not record:
            continue

        clean_record = record.strip('{}')
        pairs = clean_record.split('}{')

        marsruto_nr = None
        # Initialize values to 0. If they are found, they will be overwritten.
        siuntu_skaicius = '0' 
        svoris = '0.0'

        for pair in pairs:
            if pair.startswith('marsrutas='):
                marsruto_nr = pair.split('=')[1]
            elif pair.startswith('siuntu skaicius='):
                siuntu_skaicius = pair.split('=')[1]
            elif pair.startswith('svoris='):
                svoris = pair.split('=')[1]

        if marsruto_nr is not None:
            print('%s\t%s,%s' % (marsruto_nr, siuntu_skaicius, svoris))

if __name__ == "__main__":
    run_mapper()