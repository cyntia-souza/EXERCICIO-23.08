from abc import ABC, abstractmethod

# --- Interface comum para todos os tipos de venda ---
class VendaIngresso(ABC):
    @abstractmethod
    def vender(self, filme, idade_cliente):
        pass


# --- Classe real que realiza a venda ---
class VendaIngressoReal(VendaIngresso):
    def vender(self, filme, idade_cliente):
        print(f"Ingresso vendido para o filme '{filme.titulo}' por R$ {filme.preco:.2f}.")


# --- Classe Filme (apenas para organizar melhor os dados) ---
class Filme:
    def __init__(self, titulo, classificacao, preco):
        self.titulo = titulo
        self.classificacao = classificacao
        self.preco = preco


# --- Proxy que controla o acesso à venda ---
class VendaIngressoProxy(VendaIngresso):
    def __init__(self):
        self.venda_real = VendaIngressoReal()

    def vender(self, filme, idade_cliente):
        # Validação de idade antes da venda
        if filme.classificacao >= 18 and idade_cliente < 18:
            print(f"❌ Venda negada: o filme '{filme.titulo}' é para maiores de 18 anos.")
        else:
            print("✅ Idade validada. Prosseguindo com a venda...")
            self.venda_real.vender(filme, idade_cliente)


# --- Testando o sistema ---
if __name__ == "__main__":
    # Criando alguns filmes
    filme_infantil = Filme("Toy Story", classificacao=0, preco=20.00)
    filme_adulto = Filme("Deadpool 3", classificacao=18, preco=25.00)

    # Criando o proxy
    proxy = VendaIngressoProxy()

    # Testes
    print("\n--- Tentativa 1: Criança comprando filme infantil ---")
    proxy.vender(filme_infantil, idade_cliente=10)

    print("\n--- Tentativa 2: Adolescente tentando comprar filme +18 ---")
    proxy.vender(filme_adulto, idade_cliente=16)

    print("\n--- Tentativa 3: Adulto comprando filme +18 ---")
    proxy.vender(filme_adulto, idade_cliente=20)
