"""Operações básicas de controle de estoque do MVP."""

def cadastrar_item(estoque, codigo, nome, quantidade_inicial=0):
    """Cadastra um item e sua quantidade inicial."""
    if not codigo or not nome:
        raise ValueError("Código e nome são obrigatórios.")
    if codigo in estoque:
        raise ValueError("Já existe um item com esse código.")
    if not isinstance(quantidade_inicial, int) or quantidade_inicial < 0:
        raise ValueError("A quantidade inicial deve ser um inteiro não negativo.")

    estoque[codigo] = {"nome": nome, "quantidade": quantidade_inicial}
    return estoque[codigo]


def registrar_entrada(estoque, codigo, quantidade):
    """Adiciona unidades ao estoque."""
    if codigo not in estoque:
        raise ValueError("Item não encontrado.")
    if not isinstance(quantidade, int) or quantidade <= 0:
        raise ValueError("A entrada deve ser um inteiro maior que zero.")

    estoque[codigo]["quantidade"] += quantidade
    return estoque[codigo]["quantidade"]


def registrar_saida(estoque, codigo, quantidade):
    """Retira unidades do estoque, impedindo saldo negativo."""
    if codigo not in estoque:
        raise ValueError("Item não encontrado.")
    if not isinstance(quantidade, int) or quantidade <= 0:
        raise ValueError("A saída deve ser um inteiro maior que zero.")
    if estoque[codigo]["quantidade"] < quantidade:
        raise ValueError("Estoque insuficiente.")

    estoque[codigo]["quantidade"] -= quantidade
    return estoque[codigo]["quantidade"]


def consultar_estoque(estoque, codigo=None):
    """Consulta um item específico ou lista todos os itens."""
    if codigo is not None:
        if codigo not in estoque:
            raise ValueError("Item não encontrado.")
        return {"codigo": codigo, **estoque[codigo]}
    return [{"codigo": chave, **item} for chave, item in estoque.items()]
