BJM_NARXI = 315000  # 1 BJM = 315k

def hisobla(buzilish, oldingi_soni):
    baza = buzilish["bjm"] * BJM_NARXI
    daraja = baza * buzilish["koeff"]

    if oldingi_soni > 0:
        daraja *= (1 + oldingi_soni)

    return int(daraja)
