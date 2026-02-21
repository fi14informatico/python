#Un pirata reparte monedas de oro entre su tripulación.
#La función debería devolver cuántas monedas recibe cada pirata y cuántas sobran.
def repartir_tesoro(moneda_totales, piratas):
    monedas_por_pirata = moneda_totales // piratas
    sobrantes = moneda_totales % piratas
    return monedas_por_pirata, sobrantes

print(repartir_tesoro(100, 6))