import textwrap
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Optional

class Cliente:
    """
    Classe que representa um cliente do banco.

    Atributos:
        endereco (str): O endereço do cliente.
        contas (List[Conta]): Lista de contas bancárias associadas ao cliente.
    """
    def __init__(self, endereco: str):
        self.endereco = endereco
        self.contas: List[Conta] = []

    def realizar_transacao(self, conta: 'Conta', transacao: 'Transacao'):
        """Registra uma transação na conta do cliente."""
        transacao.registrar(conta)

    def adicionar_conta(self, conta: 'Conta'):
        """Adiciona uma nova conta à lista de contas do cliente."""
        self.contas.append(conta)


class PessoaFisica(Cliente):
    """
    Classe que representa um cliente do tipo Pessoa Física.

    Atributos:
        nome (str): Nome do cliente.
        data_nascimento (str): Data de nascimento do cliente.
        cpf (str): CPF do cliente.
    """
    def __init__(self, nome: str, data_nascimento: str, cpf: str, endereco: str):
        super().__init__(endereco)
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.cpf = cpf


class Conta:
    """
    Classe base para contas bancárias.

    Atributos:
        _saldo (float): Saldo da conta.
        _numero (int): Número da conta.
        _agencia (str): Agência da conta.
        _cliente (Cliente): Cliente associado à conta.
        _historico (Historico): Histórico de transações da conta.
    """
    def __init__(self, numero: int, cliente: Cliente):
        self._saldo = 0.0
        self._numero = numero
        self._agencia = "0001"
        self._cliente = cliente
        self._historico = Historico()

    @classmethod
    def nova_conta(cls, cliente: Cliente, numero: int) -> 'Conta':
        """Cria uma nova conta."""
        return cls(numero, cliente)

    @property
    def saldo(self) -> float:
        return self._saldo

    @property
    def numero(self) -> int:
        return self._numero

    @property
    def agencia(self) -> str:
        return self._agencia

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def historico(self) -> 'Historico':
        return self._historico

    def sacar(self, valor: float) -> bool:
        """Realiza um saque na conta."""
        if valor > self._saldo:
            print("\n@@@ Operação falhou! Você não tem saldo suficiente. @@@")
            return False
        elif valor > 0:
            self._saldo -= valor
            print("\n=== Saque realizado com sucesso! ===")
            return True
        else:
            print("\n@@@ Operação falhou! O valor informado é inválido. @@@")
            return False

    def depositar(self, valor: float) -> bool:
        """Realiza um depósito na conta."""
        if valor > 0:
            self._saldo += valor
            print("\n=== Depósito realizado com sucesso! ===")
            return True
        else:
            print("\n@@@ Operação falhou! O valor informado é inválido. @@@")
            return False


class ContaCorrente(Conta):
    """
    Classe que representa uma Conta Corrente.

    Atributos:
        _limite (float): Limite de saque por transação.
        _limite_saques (int): Número máximo de saques diários.
    """
    def __init__(self, numero: int, cliente: Cliente, limite: float = 500.0, limite_saques: int = 3):
        super().__init__(numero, cliente)
        self._limite = limite
        self._limite_saques = limite_saques

    def sacar(self, valor: float) -> bool:
        """Realiza um saque em uma conta corrente, com validações de limite."""
        saques_realizados = len(
            [transacao for transacao in self.historico.transacoes if transacao["tipo"] == Saque.__name__]
        )

        if valor > self._limite:
            print("\n@@@ Operação falhou! O valor do saque excede o limite de R$ 500.00 por transação. @@@")
            return False
        elif saques_realizados >= self._limite_saques:
            print("\n@@@ Operação falhou! Número máximo de saques excedido. @@@")
            return False
        else:
            return super().sacar(valor)

    def __str__(self) -> str:
        return f"""
            Agência:\t{self.agencia}
            C/C:\t\t{self.numero}
            Titular:\t{self.cliente.nome}
        """


class Historico:
    """
    Classe que armazena o histórico de transações de uma conta.
    """
    def __init__(self):
        self._transacoes = []

    @property
    def transacoes(self) -> list:
        return self._transacoes

    def adicionar_transacao(self, transacao: 'Transacao'):
        """Adiciona uma nova transação ao histórico."""
        self._transacoes.append(
            {
                "tipo": transacao.__class__.__name__,
                "valor": transacao.valor,
                "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            }
        )


class Transacao(ABC):
    """Classe abstrata para transações."""
    @property
    @abstractmethod
    def valor(self) -> float:
        pass

    @abstractmethod
    def registrar(self, conta: Conta):
        pass


class Saque(Transacao):
    """Classe para transações de saque."""
    def __init__(self, valor: float):
        self._valor = valor

    @property
    def valor(self) -> float:
        return self._valor

    def registrar(self, conta: Conta):
        """Registra um saque na conta."""
        if conta.sacar(self.valor):
            conta.historico.adicionar_transacao(self)


class Deposito(Transacao):
    """Classe para transações de depósito."""
    def __init__(self, valor: float):
        self._valor = valor

    @property
    def valor(self) -> float:
        return self._valor

    def registrar(self, conta: Conta):
        """Registra um depósito na conta."""
        if conta.depositar(self.valor):
            conta.historico.adicionar_transacao(self)


def menu():
    """Exibe o menu principal e retorna a opção do usuário."""
    menu_text = """

    ================ MENU =================
    [d]	Depositar
    [s]	Sacar
    [e]	Extrato
    [nc]	Nova conta
    [lc]	Listar contas
    [nu]	Novo usuário
    [q]	Sair
    => """
    return input(textwrap.dedent(menu_text))


def filtrar_cliente(cpf: str, clientes: List[PessoaFisica]) -> Optional[PessoaFisica]:
    """Filtra um cliente da lista pelo CPF."""
    clientes_filtrados = [cliente for cliente in clientes if cliente.cpf == cpf]
    return clientes_filtrados[0] if clientes_filtrados else None


def recuperar_conta_cliente(cliente: PessoaFisica) -> Optional[Conta]:
    """Recupera a conta de um cliente, permitindo a escolha se houver mais de uma."""
    if not cliente.contas:
        print("\n@@@ Cliente não possui conta! @@@")
        return None

    if len(cliente.contas) == 1:
        return cliente.contas[0]

    print("\nContas do cliente:")
    for i, conta in enumerate(cliente.contas):
        print(f"[{i+1}] Agência: {conta.agencia}, C/C: {conta.numero}")

    try:
        escolha = int(input("Escolha o número da conta: ")) - 1
        if 0 <= escolha < len(cliente.contas):
            return cliente.contas[escolha]
        else:
            print("\n@@@ Opção inválida! @@@")
            return None
    except ValueError:
        print("\n@@@ Entrada inválida! Por favor, insira um número. @@@")
        return None


def depositar(clientes: List[PessoaFisica]):
    """Função para realizar um depósito."""
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        print("\n@@@ Cliente não encontrado! @@@")
        return

    try:
        valor = float(input("Informe o valor do depósito: "))
    except ValueError:
        print("\n@@@ Valor inválido! Operação cancelada. @@@")
        return

    transacao = Deposito(valor)
    conta = recuperar_conta_cliente(cliente)

    if conta:
        cliente.realizar_transacao(conta, transacao)


def sacar(clientes: List[PessoaFisica]):
    """Função para realizar um saque."""
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        print("\n@@@ Cliente não encontrado! @@@")
        return

    try:
        valor = float(input("Informe o valor do saque: "))
    except ValueError:
        print("\n@@@ Valor inválido! Operação cancelada. @@@")
        return

    transacao = Saque(valor)
    conta = recuperar_conta_cliente(cliente)

    if conta:
        cliente.realizar_transacao(conta, transacao)


def exibir_extrato(clientes: List[PessoaFisica]):
    """Função para exibir o extrato de uma conta."""
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        print("\n@@@ Cliente não encontrado! @@@")
        return

    conta = recuperar_conta_cliente(cliente)
    if not conta:
        return

    print("\n================ EXTRATO ================")
    transacoes = conta.historico.transacoes
    extrato = ""
    if not transacoes:
        extrato = "Não foram realizadas movimentações."
    else:
        for transacao in transacoes:
            extrato += f"\n{transacao['data']} - {transacao['tipo']}:\n\tR$ {transacao['valor']:.2f}"

    print(extrato)
    print(f"\nSaldo:\n\tR$ {conta.saldo:.2f}")
    print("==========================================")


def criar_cliente(clientes: List[PessoaFisica]):
    """Função para criar um novo cliente."""
    cpf = input("Informe o CPF (somente número): ")
    if filtrar_cliente(cpf, clientes):
        print("\n@@@ Já existe cliente com esse CPF! @@@")
        return

    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")

    cliente = PessoaFisica(nome=nome, data_nascimento=data_nascimento, cpf=cpf, endereco=endereco)
    clientes.append(cliente)

    print("\n=== Cliente criado com sucesso! ===")


def criar_conta(numero_conta: int, clientes: List[PessoaFisica], contas: List[Conta]):
    """Função para criar uma nova conta."""
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)

    if not cliente:
        print("\n@@@ Cliente não encontrado, fluxo de criação de conta encerrado! @@@")
        return

    conta = ContaCorrente.nova_conta(cliente=cliente, numero=numero_conta)
    contas.append(conta)
    cliente.adicionar_conta(conta)

    print("\n=== Conta criada com sucesso! ===")


def listar_contas(contas: List[Conta]):
    """Função para listar todas as contas."""
    if not contas:
        print("\n@@@ Nenhuma conta cadastrada. @@@")
        return
    for conta in contas:
        print("=" * 100)
        print(textwrap.dedent(str(conta)))


def main():
    """Função principal que executa o programa do banco."""
    clientes: List[PessoaFisica] = []
    contas: List[Conta] = []

    while True:
        opcao = menu()

        if opcao == "d":
            depositar(clientes)
        elif opcao == "s":
            sacar(clientes)
        elif opcao == "e":
            exibir_extrato(clientes)
        elif opcao == "nu":
            criar_cliente(clientes)
        elif opcao == "nc":
            numero_conta = len(contas) + 1
            criar_conta(numero_conta, clientes, contas)
        elif opcao == "lc":
            listar_contas(contas)
        elif opcao == "q":
            print("\nSaindo do sistema... Até logo!")
            break
        else:
            print("\n@@@ Operação inválida, por favor selecione novamente a operação desejada. @@@")


if __name__ == "__main__":
    main()