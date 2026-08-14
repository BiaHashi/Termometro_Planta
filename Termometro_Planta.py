class TermometroPlanta:
    def __init__(self):
        self.__temperatura = 25

    def registrar_temperatura(self, nova_temp):
        if 10 <= nova_temp <= 40:
            self.__temperatura = nova_temp

        else:
            print("Temperatura fora do ideal ⚠")

    @property
    def temperatura(self):
        return self.__temperatura
    
term1 = TermometroPlanta()
print(f"Temperatura inicial: {term1.temperatura}°C")

valores = [22, 15, 41, 39, 7, 37]

for valor in valores:
    term1.registrar_temperatura(valor)
    print(f"Tempersatura atual> {term1.temperatura}°C\n")