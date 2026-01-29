"""API FastAPI para o agente de e-commerce"""

import sys
import os
from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import settings
from src.agent import AgenteEcommerce


# ====== Modelos de Requisição/Resposta ======

class MensagemCliente(BaseModel):
    """Modelo para mensagem do cliente"""
    texto: str
    id_sessao: Optional[str] = None


class RespostaAgente(BaseModel):
    """Modelo para resposta do agente"""
    texto_resposta: str
    ferramentas_usadas: list[str]
    dados_obtidos: list[dict]


# ====== Inicialização ======

app = FastAPI(
    title=settings.app_name,
    description="API do Agente de IA para E-commerce de Roupa",
    version="1.0.0"
)

agente = AgenteEcommerce()


# ====== Rotas ======

@app.get("/", tags=["health"])
async def root():
    """Endpoint raiz - verifica se a API está funcionando"""
    return {
        "status": "ativo",
        "app": settings.app_name,
        "versao": "1.0.0"
    }


@app.get("/health", tags=["health"])
async def health_check():
    """Verifica a saúde da API"""
    return {
        "status": "saudável",
        "servico": settings.app_name
    }


@app.post("/chat", response_model=RespostaAgente, tags=["chat"])
async def chat(mensagem: MensagemCliente):
    """Envia uma mensagem para o agente e recebe uma resposta
    
    Args:
        mensagem: Objeto contendo o texto da mensagem do cliente
    
    Returns:
        RespostaAgente com o texto da resposta e ferramentas usadas
    """
    if not mensagem.texto or not mensagem.texto.strip():
        raise HTTPException(status_code=400, detail="Mensagem não pode estar vazia")
    
    try:
        resultado = agente.processar_entrada(mensagem.texto)
        return RespostaAgente(
            texto_resposta=resultado["mensagem"],
            ferramentas_usadas=resultado["ferramentas_usadas"],
            dados_obtidos=resultado["dados_obtidos"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar mensagem: {str(e)}")


@app.get("/produtos", tags=["produtos"])
async def listar_produtos(categoria: Optional[str] = None, cor: Optional[str] = None):
    """Lista produtos disponíveis
    
    Args:
        categoria: Filtro por categoria (opcional)
        cor: Filtro por cor (opcional)
    
    Returns:
        Lista de produtos
    """
    from src.tools import buscar_produtos
    try:
        produtos = buscar_produtos(categoria=categoria, cor=cor)
        return {"produtos": produtos, "total": len(produtos)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao buscar produtos: {str(e)}")


@app.get("/produtos/{id_produto}", tags=["produtos"])
async def obter_produto(id_produto: str):
    """Obtém detalhes de um produto específico
    
    Args:
        id_produto: ID do produto
    
    Returns:
        Detalhes do produto
    """
    from src.tools import obter_detalhes_produto
    try:
        produto = obter_detalhes_produto(id_produto)
        if "erro" in produto:
            raise HTTPException(status_code=404, detail=produto["erro"])
        return produto
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao buscar produto: {str(e)}")


@app.get("/pedidos/{id_pedido}", tags=["pedidos"])
async def rastrear_pedido(id_pedido: str):
    """Rastreia um pedido
    
    Args:
        id_pedido: ID do pedido
    
    Returns:
        Informações do pedido
    """
    from src.tools import rastrear_pedido
    try:
        pedido = rastrear_pedido(id_pedido)
        if "erro" in pedido:
            raise HTTPException(status_code=404, detail=pedido["erro"])
        return pedido
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao rastrear pedido: {str(e)}")


@app.get("/politicas/{tipo}", tags=["politicas"])
async def obter_politica(tipo: str):
    """Obtém informações sobre uma política
    
    Args:
        tipo: Tipo de política (devolucao, frete, garantia, trocas, pagamento)
    
    Returns:
        Descrição da política
    """
    from src.tools import obter_politica as get_politica
    try:
        politica = get_politica(tipo)
        if "não encontrada" in politica:
            raise HTTPException(status_code=404, detail=politica)
        return {"tipo": tipo, "descricao": politica}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao buscar política: {str(e)}")


@app.get("/recomendacoes", tags=["recomendacoes"])
async def recomendar(preferencia: str):
    """Obtém recomendações de produtos
    
    Args:
        preferencia: Descrição da preferência do cliente
    
    Returns:
        Lista de produtos recomendados
    """
    from src.tools import recomendar_produtos
    try:
        recomendacoes = recomendar_produtos(preferencia)
        return {"preferencia": preferencia, "recomendacoes": recomendacoes}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao gerar recomendações: {str(e)}")


# ====== Manipulador de erros ======

@app.exception_handler(Exception)
async def exception_handler(request, exc):
    """Tratamento geral de exceções"""
    return {
        "erro": str(exc),
        "tipo": type(exc).__name__
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.app_debug
    )
