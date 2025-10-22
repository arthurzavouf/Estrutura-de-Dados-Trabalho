from .veiculo import Veiculo
class CarroPasseio(Veiculo):
    
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem, 
                 numero_portas, tipo_combustivel):
        
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self.__numero_portas = numero_portas
        self.__tipo_combustivel = tipo_combustivel
    
    def get_numero_portas(self):
        return self.__numero_portas
    
    def set_numero_portas(self, numero_portas):
        self.__numero_portas = numero_portas
    
    def get_tipo_combustivel(self):
        return self.__tipo_combustivel
    
    def set_tipo_combustivel(self, tipo_combustivel):
        self.__tipo_combustivel = tipo_combustivel
    
    def calcular_depreciacao(self, anos_uso, taxa_extra=0.05):
       
        depreciacao = taxa_extra * anos_uso
        
        print(f"\n{'='*60}")
        print(f"CÁLCULO DE DEPRECIAÇÃO")
        print(f"{'='*60}")
        print(f"Veículo: {self.get_marca()} {self.get_modelo()}")
        print(f"Anos de uso: {anos_uso}")
        print(f"Taxa extra aplicada: {taxa_extra * 100:.2f}%")
        print(f"Depreciação calculada: {depreciacao * 100:.2f}%")
        print(f"{'='*60}\n")
        
        return depreciacao
    
    def exibir_informacoes(self, detalhado=False):
       
        print(f"\n{'='*60}")
        print(f"INFORMAÇÕES DO CARRO DE PASSEIO")
        print(f"{'='*60}")
        
        if detalhado:
            print(f"Marca: {self.get_marca()}")
            print(f"Modelo: {self.get_modelo()}")
            print(f"Ano de Fabricação: {self.get_ano_fabricacao()}")
            print(f"Chassi: {self.get_chassi()}")
            print(f"Cor: {self.get_cor()}")
            print(f"Quilometragem: {self.get_quilometragem():.2f} km")
            print(f"Número de Portas: {self.__numero_portas}")
            print(f"Tipo de Combustível: {self.__tipo_combustivel}")
        else:
            print(f"Marca: {self.get_marca()}")
            print(f"Modelo: {self.get_modelo()}")
            print(f"Quilometragem: {self.get_quilometragem():.2f} km")
            print(f"Número de Portas: {self.__numero_portas}")
            print(f"Tipo de Combustível: {self.__tipo_combustivel}")
        
        print(f"{'='*60}\n")
