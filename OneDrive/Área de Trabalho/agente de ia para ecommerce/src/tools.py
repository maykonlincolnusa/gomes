"""Ferramentas disponíveis para o agente de IA"""

from typing import Optional
from pydantic import BaseModel, Field


# ====== Modelos de Dados ======

class Produto(BaseModel):
    """Modelo de dados para um produto"""
    id: str
    nome: str
    categoria: str
    preco: float
    tamanhos_disponiveis: list[str]
    cores: list[str]
    descricao: str
    estoque: int


class Pedido(BaseModel):
    """Modelo de dados para um pedido"""
    id_pedido: str
    data_pedido: str
    status: str
    itens: list[str]
    total: float
    rastreamento: Optional[str] = None


# ====== Banco de Dados Simulado ======

CATALOGO_PRODUTOS = [
    Produto(
        id="1",
        nome="Camiseta Básica Branca",
        categoria="camisetas",
        preco=49.90,
        tamanhos_disponiveis=["P", "M", "G", "GG"],
        cores=["branco", "preto", "cinza"],
        descricao="Camiseta 100% algodão, confortável para o dia a dia",
        estoque=150
    ),
    Produto(
        id="2",
        nome="Calça Jeans Premium",
        categoria="calças",
        preco=129.90,
        tamanhos_disponiveis=["P", "M", "G", "GG"],
        cores=["azul escuro", "azul claro", "preto"],
        descricao="Calça jeans de alta qualidade com acabamento premium",
        estoque=85
    ),
    Produto(
        id="3",
        nome="Blusa de Inverno Aconchegante",
        categoria="blusas",
        preco=89.90,
        tamanhos_disponiveis=["P", "M", "G"],
        cores=["cinza", "vinho", "preto"],
        descricao="Blusa quente e aconchegante para os dias frios",
        estoque=60
    ),
    Produto(
        id="4",
        nome="Shorts Jeans Casual",
        categoria="shorts",
        preco=69.90,
        tamanhos_disponiveis=["P", "M", "G", "GG"],
        cores=["azul", "preto"],
        descricao="Shorts jeans perfeito para o verão",
        estoque=120
    ),
    Produto(
        id="5",
        nome="Vestido Social Elegante",
        categoria="vestidos",
        preco=199.90,
        tamanhos_disponiveis=["P", "M", "G"],
        cores=["preto", "marrom", "vinho"],
        descricao="Vestido elegante para ocasiões especiais",
        estoque=45
    ),
]

PEDIDOS_EXEMPLO = [
    Pedido(
        id_pedido="PED001",
        data_pedido="2025-01-25",
        status="Entregue",
        itens=["Camiseta Básica Branca", "Calça Jeans Premium"],
        total=179.80,
        rastreamento="BR1234567890"
    ),
    Pedido(
        id_pedido="PED002",
        data_pedido="2025-01-28",
        status="Em Trânsito",
        itens=["Blusa de Inverno Aconchegante"],
        total=89.90,
        rastreamento="BR0987654321"
    ),
]

POLITICAS = {
    "devolucao": "Aceitamos devoluções em até 30 dias após a compra, desde que o produto esteja não utilizado e com embalagem original.",
    "frete": "Frete grátis para compras acima de R$ 150. Para outras compras, o frete varia de R$ 15 a R$ 45 dependendo da região.",
    "garantia": "Todos os produtos têm garantia de 1 ano contra defeitos de fabricação.",
    "trocas": "Você pode trocar o produto em até 30 dias se não gostar do tamanho ou cor, sem custos adicionais.",
    "pagamento": "Aceitamos pagamento via cartão de crédito (até 12x), débito, Pix e boleto bancário.",
}


# ====== Funções de Ferramenta ======

def buscar_produtos(categoria: Optional[str] = None, cor: Optional[str] = None) -> list[dict]:
    """Busca produtos no catálogo
    
    Args:
        categoria: Categoria do produto (opcional)
        cor: Cor do produto (opcional)
    
    Returns:
        Lista de produtos encontrados
    """
    resultados = CATALOGO_PRODUTOS
    
    if categoria:
        resultados = [p for p in resultados if p.categoria.lower() == categoria.lower()]
    
    if cor:
        resultados = [p for p in resultados if cor.lower() in [c.lower() for c in p.cores]]
    
    return [
        {
            "id": p.id,
            "nome": p.nome,
            "preco": p.preco,
            "cores": p.cores,
            "tamanhos": p.tamanhos_disponiveis,
            "em_estoque": p.estoque > 0
        }
        for p in resultados
    ]


def obter_detalhes_produto(id_produto: str) -> dict:
    """Obtém detalhes completos de um produto
    
    Args:
        id_produto: ID do produto
    
    Returns:
        Detalhes do produto
    """
    for produto in CATALOGO_PRODUTOS:
        if produto.id == id_produto:
            return {
                "id": produto.id,
                "nome": produto.nome,
                "categoria": produto.categoria,
                "preco": produto.preco,
                "descricao": produto.descricao,
                "cores": produto.cores,
                "tamanhos": produto.tamanhos_disponiveis,
                "estoque": produto.estoque
            }
    return {"erro": "Produto não encontrado"}


def rastrear_pedido(id_pedido: str) -> dict:
    """Rastreia um pedido
    
    Args:
        id_pedido: ID do pedido
    
    Returns:
        Informações do pedido
    """
    for pedido in PEDIDOS_EXEMPLO:
        if pedido.id_pedido == id_pedido:
            return {
                "id_pedido": pedido.id_pedido,
                "data": pedido.data_pedido,
                "status": pedido.status,
                "itens": pedido.itens,
                "total": pedido.total,
                "rastreamento": pedido.rastreamento
            }
    return {"erro": "Pedido não encontrado"}


def obter_politica(tipo: str) -> str:
    """Obtém informações de políticas
    
    Args:
        tipo: Tipo de política (devolucao, frete, garantia, trocas, pagamento)
    
    Returns:
        Descrição da política
    """
    tipo_lower = tipo.lower()
    if tipo_lower in POLITICAS:
        return POLITICAS[tipo_lower]
    return f"Política '{tipo}' não encontrada. Disponíveis: {', '.join(POLITICAS.keys())}"


def recomendar_produtos(preferencia: str) -> list[dict]:
    """Recomenda produtos baseado em preferências
    
    Args:
        preferencia: Descrição da preferência (ex: "camiseta confortável", "roupa para frio")
    
    Returns:
        Lista de produtos recomendados
    """
    preferencia_lower = preferencia.lower()
    recomendacoes = []
    
    # Lógica simples de recomendação
    if any(palavra in preferencia_lower for palavra in ["frio", "inverno", "quente", "aconchego"]):
        recomendacoes = [p for p in CATALOGO_PRODUTOS if p.categoria in ["blusas", "jaquetas"]]
    elif any(palavra in preferencia_lower for palavra in ["verão", "quente", "leve"]):
        recomendacoes = [p for p in CATALOGO_PRODUTOS if p.categoria in ["camisetas", "shorts"]]
    elif any(palavra in preferencia_lower for palavra in ["ocasião", "evento", "elegante", "social"]):
        recomendacoes = [p for p in CATALOGO_PRODUTOS if p.categoria in ["vestidos"]]
    else:
        recomendacoes = CATALOGO_PRODUTOS[:3]
    
    return [
        {
            "id": p.id,
            "nome": p.nome,
            "preco": p.preco,
            "categoria": p.categoria,
            "cores": p.cores
        }
        for p in recomendacoes
    ]
