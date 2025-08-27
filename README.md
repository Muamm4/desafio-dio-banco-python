# Simple Banking System Simulation

Este é um projeto simples em Python que simula as operações básicas de um sistema bancário utilizando conceitos de Programação Orientada a Objetos (POO).

## Funcionalidades

O sistema permite realizar as seguintes operações:

- **Criar Novo Usuário (Cliente):** Cadastra um novo cliente (Pessoa Física) no sistema, solicitando nome, data de nascimento, CPF e endereço.
- **Criar Nova Conta Corrente:** Cria uma nova conta corrente associada a um cliente existente. O número da conta é gerado sequencialmente.
- **Listar Contas:** Exibe uma lista com todas as contas correntes cadastradas, mostrando agência, número da conta e titular.
- **Depositar:** Realiza depósitos em uma conta específica.
- **Sacar:** Efetua saques de uma conta, respeitando um limite de R$ 500,00 por transação e um máximo de 3 saques.
- **Exibir Extrato:** Mostra o histórico de transações (depósitos e saques) e o saldo atual de uma conta.

## Como Executar

1. Certifique-se de ter o Python 3 instalado.
2. Salve o código em um arquivo chamado `main.py`.
3. Abra um terminal ou prompt de comando no diretório onde você salvou o arquivo.
4. Execute o seguinte comando:

   ```bash
   python main.py
   ```

5. O menu interativo será exibido no terminal, permitindo que você utilize as funcionalidades do sistema.

## Estrutura do Código

O código está estruturado em classes para representar as entidades do sistema bancário:

- `Cliente`: Classe base para clientes.
- `PessoaFisica`: Herda de `Cliente` e representa um cliente individual com CPF.
- `Conta`: Classe base para contas bancárias, contendo a lógica de saldo, depósito e saque.
- `ContaCorrente`: Herda de `Conta` e implementa as regras específicas da conta corrente (limites de saque).
- `Historico`: Armazena e gerencia a lista de transações de uma conta.
- `Transacao`, `Saque`, `Deposito`: Classes que modelam as operações de transação de forma polimórfica.

Além das classes, existem funções que controlam o fluxo do programa, como a exibição do menu e a interação com o usuário para cada operação.
