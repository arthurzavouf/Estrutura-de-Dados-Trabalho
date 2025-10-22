from classes import CarroPasseio, CaminhaoCarga

def main():
   
    print("\n" + "="*60)
    print("SISTEMA DE GERENCIAMENTO DE FROTA")
    print("="*60 + "\n")
    
    # Criando um Carro de Passeio
    print(">>> Criando um Carro de Passeio...")
    carro = CarroPasseio(
        marca="Toyota",
        modelo="Corolla",
        ano_fabricacao=2020,
        chassi="9BWZZZ377VT004251",
        cor="Prata",
        quilometragem=45000.50,
        numero_portas=4,
        tipo_combustivel="Gasolina"
    )
    
    # Criando um Caminhão de Carga
    print(">>> Criando um Caminhão de Carga...")
    caminhao = CaminhaoCarga(
        marca="Scania",
        modelo="R450",
        ano_fabricacao=2019,
        chassi="9BSR4X2V0KR123456",
        cor="Branco",
        quilometragem=120000.75,
        capacidade_toneladas=25.5,
        eixos=3
    )
    
    print("\n" + "="*60)
    print("DEMONSTRAÇÃO DE FUNCIONALIDADES")
    print("="*60 + "\n")
    
    # Demonstrando métodos do Carro de Passeio
    print(">>> CARRO DE PASSEIO <<<")
    
    # Exibindo informações resumidas
    print("\n--- Informações Resumidas ---")
    carro.exibir_informacoes(detalhado=False)
    
    # Exibindo informações detalhadas
    print("--- Informações Detalhadas ---")
    carro.exibir_informacoes(detalhado=True)
    
    # Registrando manutenção
    carro.registrar_manutencao("Troca de óleo e filtros", 350.00)
    
    # Calculando depreciação
    anos_uso = 2025 - carro.get_ano_fabricacao()
    carro.calcular_depreciacao(anos_uso, taxa_extra=0.08)
    
    print("\n" + "="*60 + "\n")
    
    # Demonstrando métodos do Caminhão de Carga
    print(">>> CAMINHÃO DE CARGA <<<")
    
    # Exibindo informações resumidas
    print("\n--- Informações Resumidas ---")
    caminhao.exibir_informacoes(detalhado=False)
    
    # Exibindo informações detalhadas
    print("--- Informações Detalhadas ---")
    caminhao.exibir_informacoes(detalhado=True)
    
    # Registrando manutenção
    caminhao.registrar_manutencao("Revisão completa do motor", 2500.00)
    
    # Registrando vistoria sem multa
    caminhao.registrar_vistoria("Vistoria de rotina anual", multa=0)
    
    # Registrando vistoria com multa
    caminhao.registrar_vistoria("Excesso de peso detectado", multa=850.00)
    
    print("\n" + "="*60)
    print("DEMONSTRAÇÃO DE ENCAPSULAMENTO")
    print("="*60 + "\n")
    
    # Demonstrando uso de getters e setters
    print(">>> Modificando atributos usando setters <<<\n")
    
    print(f"Cor original do carro: {carro.get_cor()}")
    carro.set_cor("Azul Metálico")
    print(f"Nova cor do carro: {carro.get_cor()}\n")
    
    print(f"Quilometragem original do caminhão: {caminhao.get_quilometragem():.2f} km")
    caminhao.set_quilometragem(125000.00)
    print(f"Nova quilometragem do caminhão: {caminhao.get_quilometragem():.2f} km\n")
    
    print("="*60)
    print("FIM DA DEMONSTRAÇÃO")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
