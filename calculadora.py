class CalculadoraDeDesconto:

    def calcular(self, valor, vip=False):
        if valor < 0:
            raise ValueError("Valor não pode ser negativo")

        desconto = 0

        if valor < 100:
            desconto = 0
        elif 100 <= valor <= 500:
            desconto = 0.10
        else:
            desconto = 0.20

        if vip:
            desconto += 0.05

        valor_final = valor * (1 - desconto)
        return valor_final