from datetime import datetime, timedelta

def chegirma(jarima, sana):
    bugun = datetime.now()
    farq = (bugun - sana).days

    if farq <= 15:
        return int(jarima * 0.5), "50%"
    elif farq <= 30:
        return int(jarima * 0.8), "20%"
    else:
        return jarima, "0%"
