def load_buzilishlar(path):
    buzilishlar = {}
    with open(path, 'r') as f:
        for line in f:
            kod, nomi, bjm, koeff = line.strip().split('|')
            buzilishlar[kod] = {
                "nomi": nomi,
                "bjm": float(bjm),
                "koeff": float(koeff)
            }
    return buzilishlar
