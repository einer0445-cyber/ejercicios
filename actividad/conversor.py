pesos = int(input("Ingresa la cantidad de pesos colombianos (COP): "))

tasa_cambio = int(input("Ingresa la tasa de cambio actual: "))

dolares = pesos / tasa_cambio

dolares_mostrados = int(dolares * 100) / 100

print("con",pesos,"pesos colombianos puede obtener un total de " , dolares_mostrados, "dolares")



