from tipos_validos import TiposValidos
from rich.panel import Panel
from rich import print
from rich.console import Console

class Produto:
    
    def __init__(self, nome, descricao, quantidade, preco_compra, preco_venda):
        self.nome:str = nome
        self.descricao:str = descricao
        self.quantidade:int = quantidade
        self.preco_compra:float = preco_compra
        self.preco_venda:float = preco_venda

class GerenciarProdutos:
    
    def __init__(self):
        self.estoque = []
        self.tipos = TiposValidos()
        self.console = Console()   
               
    def cadastrar_produto(self):
        
        print(f'CADASTRO DE PRODUTO')
        
        nome = self.tipos.ler_texto(f'Nome do produto: ')
        descricao = self.tipos.ler_texto(f'Descrição do produto: ')
        quantidade = self.tipos.ler_inteiro(f'Quantidade: ')
        preco_compra = self.tipos.ler_float(f'Preço de compra: R$ ')
        preco_venda = self.tipos.ler_float(f'Preço de Venda: R$ ')
        
        conteudo_produto  = f"Nome            : {nome}\n"
        conteudo_produto += f"Descrição       : {descricao}\n"
        conteudo_produto += f"Quantidade      : {quantidade} un.\n"
        conteudo_produto += f"Preço de Compra : R$ {preco_compra:.2f}\n"
        conteudo_produto += f"Preço de Venda  : R$ {preco_venda:.2f}\n"
        
        pProduto = Panel(conteudo_produto, title=f"Produto: {nome}", width=40)
        print(pProduto)        
        
        while True:
            
            resposta = self.tipos.ler_texto(f'\nDeseja cadastrar esse produto? [S/N]: ').upper().strip()

            resp = resposta[0]
            
            if resp == 'S':
                produto = Produto(nome, descricao, quantidade, preco_compra, preco_venda)
                self.estoque.append(produto)
                print(f'\nProduto: {produto.nome} foi cadastrado com sucesso!\n')
                break
            
            elif resp == 'N':
                print(f'\nProduto não foi cadastrado (Cancelado pelo usuário).\n')
                break
            
            else:
                print(f'Escolha apenas Sim[S] ou Não [N].\n')

    def visualizar_produtos(self):

        if not self.estoque:
            print(f'O estoque está vazio. Sem itens para visualizar.')
            return

        painel = Panel("Produtos Cadastrados",title="TABELA DE VISUALIZAÇÃO DE PRODUTOS", style="magenta", width=50)
        print(painel)

        for i, produto in enumerate(self.estoque, start=1):

            conteudo_produto  = f'nome: {produto.nome}\n'
            conteudo_produto += f'descrição: {produto.descricao}\n'
            conteudo_produto += f'quantidade: {produto.quantidade}\n'
            conteudo_produto += f'Preço de compra: R$ {produto.preco_compra:.2f}\n'
            conteudo_produto += f'Preço de Venda: R$ {produto.preco_venda:.2f}\n'

            painel_conteudo_produto = Panel(conteudo_produto, title = f"{i}", width=50)

            self.console.print(painel_conteudo_produto)

    def escolher_produto(self, mensagem) -> int:

        # Pede o número do produto até ser um que exista na lista
        # Retorna o ÍNDICE do produto (número informado - 1)
        while True:
            item = self.tipos.ler_inteiro(mensagem)

            if 1 <= item <= len(self.estoque):
                return item - 1

            else:
                print(f'Produto não encontrado. Escolha um número entre 1 e {len(self.estoque)}.')
            
    def lista_produtos(self):
        
        if not self.estoque:
                   
                conteudo_aviso = f'O estoque está vazio. Sem itens para visualizar.'
                pAviso = Panel(conteudo_aviso, title="Aviso!", style="bold red")
                print(pAviso)
        else:
            print(f'Quantidade de produtos cadastrados: {len(self.estoque)}')
            # Percorrendo a lista para LISTAGEM
            # Utilizando enumerate para pegar ÍNDICE e PRODUTO
            for indice, produto in enumerate(self.estoque):
                print(f'{indice + 1}: -> {produto.nome}')
                
    def excluir_produto(self):
        
        if not self.estoque:
            print(f'O estoque não tem produtos, nada para excluir')
            
        else:
            opt:int = 0
            
            while True:
                print(f'Menu de Opções de Exclusão: ')
                print(
                     f'1 - Excluir ÚLTIMO PRODUTO CADASTRADO no estoque.\n'
                    +f'2 - Excluir produto ESPECÍFICO do estoque.\n'
                    +f'3 - Apagar TODO O ESTOQUE.\n'
                    +f'0 - Não quero excluir nenhum.\n'
                )
                
                opt = self.tipos.ler_inteiro(f'Sua escolha: ')
                
                if opt == 1:
                    
                    if not self.estoque:
                        print(f'A lista está sem Produtos.')
                        print(f'Não é possível remover o último elemento.\n')
                        break
                    
                    else:
                        print(F'Excluindo ÚLTIMO PRODUTO CADASTRADO.')
                        removido = self.estoque.pop()
                        print(f'Produto Removido: {removido.nome}')
                        removido = ""
                        
                elif opt == 2:
                    
                    if not self.estoque:
                        print(f'A lista está sem Produtos.')
                        print(f'Não é possível escolher um produto para ser removido.')
                        break
                        
                    else:
                        self.lista_produtos()
                        item = self.escolher_produto(f'Qual produto deseja remover do estoque?: ')
                        removido = self.estoque.pop(item)
                        print(f'{removido.nome} removido com sucesso!')
                        removido = ""
                    
                elif opt == 3:
                    
                    while True:
                    
                        if not self.estoque:
                            print(f'A lista está sem Produtos.')
                            print(f'Não é possível apagar uma lista inteira se estiver vazia.')
                            break
                    
                        else:
                            resposta = self.tipos.ler_texto(f'TEM CERTEZA DE QUE DESEJA APAGAR TODO O ESTOQUE? [S/N]: ').upper().strip()

                            if resposta == 'S':
                                print(f'Limpando estoque...')
                                self.estoque.clear()
                                print(f'Estoque limpo com sucesso!\nQuantidade de itens: {len(self.estoque)}')
                                break

                            elif resposta == 'N':
                                print(f'Retornando para menu de exclusão.')
                                break

                            else:
                                print(f'Escolha apenas S ou N.')

                elif opt == 0:
                    print(f'Cancelando exclusão de produtos...')
                    break

                else:
                    print(f'Não tem essa opção, escolha outra!')
                
    def alterar_produto(self):
             
        if not self.estoque:
            print(f'Estoque vazio, nada para alterar.')

        else:
            print(f'Produtos registrados disponíveis para alteração: ')
            
            for indice, produto in enumerate(self.estoque):
                print(f'{indice + 1}: -> {produto.nome}')
                
            opt = self.escolher_produto(f'Qual produto deseja alterar os dados?: ')
            produto = self.estoque[opt]
            
            produto.nome = self.tipos.ler_texto(f'Nome do produto: ')
            produto.descricao = self.tipos.ler_texto(f'Descrição do produto: ')
            produto.quantidade = self.tipos.ler_inteiro(f'Quantidade: ')
            produto.preco_compra = self.tipos.ler_float(f'Preço de compra: R$ ')
            produto.preco_venda = self.tipos.ler_float(f'Preço de Venda: R$ ')
            
            print(f'Produto alterado com sucesso!')
            
            while True:
                
                resposta = self.tipos.ler_texto(f'Deseja ver uma lista dos produtos para ver a alteração?: [s/n] ').lower().strip()
                
                if resposta == 's':
                    self.lista_produtos()
                    break
                
                elif resposta == 'n':
                    break
                
                else:
                    print(f'Não tem essa opção, escolha apenas s ou n')