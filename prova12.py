# Classe base
class Veiculo:
    def movimentar(self):
        print("Veículo está em movimento.")


# Subclasse Carro herdando de Veiculo
class Carro(Veiculo):
    def movimentar(self):
        print("Carro está dirigindo.")


# Subclasse Moto herdando de Veiculo
class Moto(Veiculo):
    def movimentar(self):
        print("Moto está acelerando.")


# Testando as classes
veiculo = Veiculo()
carro = Carro()
moto = Moto()

veiculo.movimentar()
carro.movimentar()
moto.movimentar()

