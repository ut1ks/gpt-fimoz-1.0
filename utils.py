def read_classification_from_file(filepath):
    vysledek = {}
    with open(filepath, 'r', encoding='utf-8') as f:
        for radek in f:
            casti = radek.strip().split()
            if len(casti) == 2:
                vysledek[casti[0]] = casti[1]
    return vysledek
