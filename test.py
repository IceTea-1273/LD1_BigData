import sys


data = sys.stdin.read()
records = data.strip().replace('}}{{', '}\n{').split('\n')

for record in records:
    if not record:
        continue

    clean_record = record.strip('{}')
    pairs = clean_record.split('}{')
    print(pairs)
