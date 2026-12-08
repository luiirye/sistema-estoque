# sistema-estoque

Sistema simples de controle de estoque feito em Python, rodando direto no terminal.
O visual dos menus e painéis é feito com a biblioteca [rich](https://github.com/Textualize/rich).

## Funcionalidades

- **Cadastrar produto**: nome, descrição, quantidade, preço de compra e preço de venda (com confirmação antes de salvar).
- **Alterar produto**: escolhe um produto da lista e informa os novos dados.
- **Excluir produto**: remove o último cadastrado, um produto específico ou apaga o estoque inteiro.
- **Listar produtos**: mostra a lista com os nomes e, se quiser, todos os detalhes de cada produto.
- **Validação de entrada**: campos de texto não ficam vazios, números inválidos ou negativos são recusados e os preços aceitam vírgula ou ponto (`10,50` ou `10.50`).

## Requisitos

- Python 3.8 ou superior
- Dependências listadas em `requirements.txt`

## Como usar

Clone o repositório:

```bash
git clone https://github.com/luiirye/sistema-estoque.git
cd sistema-estoque
```

(Opcional, mas recomendado) Crie e ative um ambiente virtual:

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o programa:

```bash
python src/main.py
```

Para sair, escolha a opção `0` no menu ou aperte `Ctrl+C`.

## Estrutura do projeto

```
src/
├── main.py           # Ponto de entrada do programa
├── menu.py           # Menu principal do estoque
├── produto.py        # Classe Produto e gerenciamento do estoque (cadastro, alteração, exclusão e listagem)
└── tipos_validos.py  # Leitura e validação dos dados digitados pelo usuário
```

## Observação

Os produtos ficam salvos apenas **em memória**, ou seja, ao encerrar o programa o estoque é apagado.
