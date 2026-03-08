#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys

def run_reducer():
    current_key = None
    total_siuntos = 0
    total_svoris = 0.0
    key = None

    for line in sys.stdin:
        line = line.strip()
        
        try:
            key, values_str = line.split('\t', 1)
            siuntu_str, svoris_str = values_str.split(',', 1)
        except ValueError:
            continue

        try:
            siuntu_count = int(siuntu_str)
            svoris_value = float(svoris_str)
        except ValueError:
            continue

        if current_key == key:
            total_siuntos += siuntu_count
            total_svoris += svoris_value
        else:
            if current_key:
                print('%s\t%d\t%.2f' % (current_key, total_siuntos, total_svoris))
            
            total_siuntos = siuntu_count
            total_svoris = svoris_value
            current_key = key

    if current_key == key:
        print('%s\t%d\t%.2f' % (current_key, total_siuntos, total_svoris))

if __name__ == "__main__":
    run_reducer()