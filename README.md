# 🧮 Calculadora CLI

Uma calculadora interativa de linha de comando desenvolvida em Python para realizar operações matemáticas básicas. Projeto enxuto, com foco em lógica, organização e experiência de uso no terminal.

## ✨ Funcionalidades

- **Soma, subtração, multiplicação e divisão**
- Interface de terminal com apresentação visual aprimorada
- Validação de entradas numéricas
- Tratamento de operadores inválidos e divisão por zero
- Exibição de resultados sem casas decimais desnecessárias
- Encerramento simples digitando `sair`
- **Sem dependências externas**

## 🚀 Como executar

### Pré-requisitos

- Python 3 instalado

### Instalação

Clone o repositório e entre na pasta:

```bash
git clone https://github.com/IcaroFMartins/calculadora-cli.git
cd calculadora-cli
```

Execute a aplicação:

```bash
python main.py
```

> Em alguns ambientes, pode ser necessário usar `python3 main.py`.

## 💻 Exemplo de uso

```text
╭────────────────────────────────────╮
│          CALCULADORA CLI           │
╰────────────────────────────────────╯
  Operações disponíveis: +  -  *  /

 Primeiro número: 12
 Operador (+ - * /): *
 Segundo número: 3

  Resultado: 36
```

## 🗂️ Estrutura do projeto

```text
calculadora-cli/
├── calculator.py   # Lógica e operações matemáticas
├── main.py         # Interface interativa no terminal
├── test_calculator.py # Testes automatizados
└── README.md       # Documentação do projeto
```

## 🧪 Testes

Execute os testes automatizados com:

```bash
python -m unittest -v
```

## 🛠️ Tecnologias

- Python
- Biblioteca padrão `unittest`

---

Desenvolvido por [Ícaro Martins](https://github.com/IcaroFMartins).
