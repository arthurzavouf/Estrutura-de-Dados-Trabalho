class Veiculo:
    
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem):
        
        self.__marca = marca
        self.__modelo = modelo
        self.__ano_fabricacao = ano_fabricacao
        self.__chassi = chassi
        self.__cor = cor
        self.__quilometragem = quilometragem
    
    def get_marca(self):
        return self.__marca
    
    def set_marca(self, marca):
        self.__marca = marca
    
    def get_modelo(self):
        return self.__modelo
    
    def set_modelo(self, modelo):
        self.__modelo = modelo
    
    def get_ano_fabricacao(self):
        return self.__ano_fabricacao
    
    def set_ano_fabricacao(self, ano_fabricacao):
        self.__ano_fabricacao = ano_fabricacao
    
    def get_chassi(self):
        return self.__chassi
    
    def set_chassi(self, chassi):
        self.__chassi = chassi
    
    def get_cor(self):
        return self.__cor
    
    def set_cor(self, cor):
        self.__cor = cor
    
    def get_quilometragem(self):
        return self.__quilometragem
    
    def set_quilometragem(self, quilometragem):
        self.__quilometragem = quilometragem
    
    def registrar_manutencao(self, tipo, custo):
       
        print(f"\n{'='*60}")
        print(f"MANUTENÇÃO REGISTRADA")
        print(f"{'='*60}")
        print(f"Veículo: {self.__marca} {self.__modelo}")
        print(f"Tipo de manutenção: {tipo}")
        print(f"Custo: R$ {custo:.2f}")
        print(f"{'='*60}\n")
    
    def exibir_informacoes(self, detalhado=False):
       
        print(f"\n{'='*60}")
        print(f"INFORMAÇÕES DO VEÍCULO")
        print(f"{'='*60}")
        
        if detalhado:
            print(f"Marca: {self.__marca}")
            print(f"Modelo: {self.__modelo}")
            print(f"Ano de Fabricação: {self.__ano_fabricacao}")
            print(f"Chassi: {self.__chassi}")
            print(f"Cor: {self.__cor}")
            print(f"Quilometragem: {self.__quilometragem:.2f} km")
        else:
            print(f"Marca: {self.__marca}")
            print(f"Modelo: {self.__modelo}")
            print(f"Quilometragem: {self.__quilometragem:.2f} km")
        
        print(f"{'='*60}\n")
