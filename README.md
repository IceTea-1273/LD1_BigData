# MapReduce panaudojimas

Šis darbas skirtas susipažinti su MapReduce programavimo modeliu ir pritaikitį jį apdorojant logistinius duomenis. Darbas yra modulio "Didžiųjų duomenų aprodojimas" 1-as laboratorinis darbas.
Darbą atliko: Aistė Makutėnaitė, DIPf-23.

## Paleidimo komandos: 

### Slenkstinis lygmuo
cat duom_full.txt | python slenkstinis_l/map.py | python slenkstinis_l/shuffle.py | python slenkstinis_l/reduce.py

### Tipinis lygmuo
cat duom_full.txt | python tipinis_l/map_zones.py | python tipinis_l/shuffle.py | python tipinis_l/reduce_zones.py


### Puikus lygmuo
cat duom_full.txt | python puikus_l/map_weekdays.py | python puikus_l/shuffle.py | python puikus_l/reduce_weekdays.py