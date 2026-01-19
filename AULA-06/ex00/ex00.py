# Declaração da Classe
class Estudante():

    # Método Construtor
    def __init__(self, nome: str, idade: int):
        # Atributos da instância
        self.nome = nome
        self.idade = idade
        self.formado = False

    # Métodos da instância
    def dados(self):
        return f"Nome: {self.nome}\nIdade: {self.idade}\nFormado: {self.formado}"
                   
    
    def formar(self):
        self.formado = True
    
    def evelhece_um_ano(self):
        self.idade += 1

# Declaraçao de objetos
estudante1 = Estudante("Vitor Bressan", 19)
print(estudante1.dados())
estudante1.evelhece_um_ano()
estudante1.formar()
print(estudante1.dados())

estudante2 = Estudante("Camilly", 21)
print(estudante2.dados())
estudante2.evelhece_um_ano()
estudante2.formar()
print(estudante2.dados())