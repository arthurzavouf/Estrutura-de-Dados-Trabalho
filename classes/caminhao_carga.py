from .veiculo import Veiculo

class CaminhaoCarga(Veiculo):

    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem,
                 capacidade_toneladas, eixos):
        
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self.__capacidade_toneladas = capacidade_toneladas
        self.__eixos = eixos
    
    def get_capacidade_toneladas(self):
        return self.__capacidade_toneladas
    
    def set_capacidade_toneladas(self, capacidade_toneladas):
        self.__capacidade_toneladas = capacidade_toneladas
    
    def get_eixos(self):
        return self.__eixos
    
    def set_eixos(self, eixos):
        self.__eixos = eixos
    
    def registrar_vistoria(self, motivo, multa=0):
        
        print(f"\n{'='*60}")
        print(f"VISTORIA REGISTRADA")
        print(f"{'='*60}")
        print(f"Veículo: {self.get_marca()} {self.get_modelo()}")
        print(f"Motivo: {motivo}")
        
        if multa > 0:
            print(f"Multa aplicada: R$ {multa:.2f}")
        else:
            print(f"Multa aplicada: Nenhuma")
        
        print(f"{'='*60}\n")
    
    def exibir_informacoes(self, detalhado=False):
       
        print(f"\n{'='*60}")
        print(f"INFORMAÇÕES DO CAMINHÃO DE CARGA")
        print(f"{'='*60}")
        
        if detalhado:
            print(f"Marca: {self.get_marca()}")
            print(f"Modelo: {self.get_modelo()}")
            print(f"Ano de Fabricação: {self.get_ano_fabricacao()}")
            print(f"Chassi: {self.get_chassi()}")
            print(f"Cor: {self.get_cor()}")
            print(f"Quilometragem: {self.get_quilometragem():.2f} km")
            print(f"Capacidade de Carga: {self.__capacidade_toneladas} toneladas")
            print(f"Número de Eixos: {self.__eixos}")
        else:
            print(f"Marca: {self.get_marca()}")
            print(f"Modelo: {self.get_modelo()}")
            print(f"Quilometragem: {self.get_quilometragem():.2f} km")
            print(f"Capacidade de Carga: {self.__capacidade_toneladas} toneladas")
            print(f"Número de Eixos: {self.__eixos}")
        
        print(f"{'='*60}\n")
