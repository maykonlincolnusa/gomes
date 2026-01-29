"""Agente de IA para atendimento ao cliente em e-commerce de roupa"""

import os
import json
import sys
from typing import Optional

# Adicionar o diretório raiz ao path para importações
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import settings
from src.tools import (
    buscar_produtos,
    obter_detalhes_produto,
    rastrear_pedido,
    obter_politica,
    recomendar_produtos
)


class AgenteEcommerce:
    """Agente de IA para atendimento ao cliente em e-commerce de roupa"""
    
    def __init__(self):
        """Inicializa o agente com as configurações"""
        self.modelo = settings.openai_model
        self.api_key = settings.openai_api_key
        self.temperatura = 0.7
        self.max_tokens = 1000
        
        # Ferramenta disponíveis
        self.ferramentas = {
            "buscar_produtos": buscar_produtos,
            "obter_detalhes_produto": obter_detalhes_produto,
            "rastrear_pedido": rastrear_pedido,
            "obter_politica": obter_politica,
            "recomendar_produtos": recomendar_produtos,
        }
        
        self.sistema_prompt = """Você é um assistente de atendimento ao cliente de uma loja de roupas online chamada "Fashion Store".
Você é amigável, profissional e sempre disposto a ajudar.

Suas responsabilidades incluem:
1. Responder perguntas sobre produtos (preço, tamanho, cores disponíveis)
2. Buscar produtos por categoria ou preferência do cliente
3. Rastrear pedidos
4. Explicar políticas de devolução, frete, garantia, trocas e pagamento
5. Fazer recomendações de produtos personalizadas
6. Resolver dúvidas de forma amigável e eficiente

Quando o cliente fazer uma pergunta, use as ferramentas disponíveis para obter informações precisas.
Sempre tente ser útil e ofereça mais sugestões quando apropriado.
Se não conseguir ajudar com algo, seja honesto e sugira que o cliente entre em contato com o atendimento especial."""
    
    def processar_entrada(self, mensagem_usuario: str) -> dict:
        """Processa a entrada do usuário e retorna a resposta
        
        Args:
            mensagem_usuario: Mensagem do usuário
        
        Returns:
            Dicionário com a resposta e ações executadas
        """
        resposta = {
            "mensagem": "",
            "ferramentas_usadas": [],
            "dados_obtidos": []
        }
        
        # Simular processamento do agente
        # Aqui você integraria com o Agno ou outro framework
        
        # Exemplo: detectar intenção da mensagem
        mensagem_lower = mensagem_usuario.lower()
        
        if any(palavra in mensagem_lower for palavra in ["camiseta", "blusa", "vestido", "calça", "shorts"]):
            # Buscar produtos
            categoria = None
            if "camiseta" in mensagem_lower or "blusa" in mensagem_lower:
                categoria = "camisetas" if "camiseta" in mensagem_lower else "blusas"
            elif "calça" in mensagem_lower:
                categoria = "calças"
            elif "vestido" in mensagem_lower:
                categoria = "vestidos"
            elif "shorts" in mensagem_lower:
                categoria = "shorts"
            
            if categoria:
                produtos = buscar_produtos(categoria=categoria)
                resposta["ferramentas_usadas"].append("buscar_produtos")
                resposta["dados_obtidos"].append({"categoria": categoria, "produtos": produtos})
                resposta["mensagem"] = f"Encontrei {len(produtos)} produto(s) da categoria '{categoria}':\n"
                for p in produtos:
                    resposta["mensagem"] += f"- {p['nome']}: R$ {p['preco']:.2f}\n"
        
        elif any(palavra in mensagem_lower for palavra in ["rastrear", "pedido", "onde está", "status"]):
            resposta["mensagem"] = "Para rastrear seu pedido, preciso do número do pedido (ex: PED001). Qual é o número do seu pedido?"
        
        elif any(palavra in mensagem_lower for palavra in ["devolução", "devolver", "trocar", "frete", "garantia", "pagamento"]):
            if "devolução" in mensagem_lower or "devolver" in mensagem_lower:
                politica = obter_politica("devolucao")
                tipo = "devolução"
            elif "trocar" in mensagem_lower:
                politica = obter_politica("trocas")
                tipo = "trocas"
            elif "frete" in mensagem_lower:
                politica = obter_politica("frete")
                tipo = "frete"
            elif "garantia" in mensagem_lower:
                politica = obter_politica("garantia")
                tipo = "garantia"
            elif "pagamento" in mensagem_lower:
                politica = obter_politica("pagamento")
                tipo = "pagamento"
            else:
                politica = "Informação não encontrada"
                tipo = "desconhecida"
            
            resposta["ferramentas_usadas"].append("obter_politica")
            resposta["dados_obtidos"].append({"tipo": tipo, "politica": politica})
            resposta["mensagem"] = f"Sobre {tipo}:\n{politica}"
        
        elif any(palavra in mensagem_lower for palavra in ["recomenda", "sugerir", "qual roupa", "o que você acha"]):
            preferencia = mensagem_usuario
            recomendacoes = recomendar_produtos(preferencia)
            resposta["ferramentas_usadas"].append("recomendar_produtos")
            resposta["dados_obtidos"].append({"preferencia": preferencia, "recomendacoes": recomendacoes})
            resposta["mensagem"] = "Com base na sua preferência, recomendo:\n"
            for r in recomendacoes:
                resposta["mensagem"] += f"- {r['nome']}: R$ {r['preco']:.2f} ({r['categoria']})\n"
        
        else:
            resposta["mensagem"] = """Olá! Bem-vindo à Fashion Store! 👋
Como posso ajudar você hoje? Posso:
- 👕 Buscar produtos por categoria
- 💰 Mostrar preços e disponibilidade
- 📦 Rastrear seu pedido
- 📋 Explicar nossas políticas
- ✨ Fazer recomendações personalizadas

O que você gostaria de fazer?"""
        
        return resposta
    
    def chat(self, mensagem: str) -> str:
        """Interface simples de chat
        
        Args:
            mensagem: Mensagem do usuário
        
        Returns:
            Resposta do agente
        """
        resultado = self.processar_entrada(mensagem)
        return resultado["mensagem"]


if __name__ == "__main__":
    # Teste básico do agente
    agente = AgenteEcommerce()
    
    print("=" * 60)
    print("Agente de Atendimento - Fashion Store")
    print("=" * 60)
    print()
    
    # Exemplos de interação
    exemplos = [
        "Olá!",
        "Vocês têm camisetas?",
        "Qual é a política de devolução?",
        "Recomende algo para o frio",
        "Como posso rastrear meu pedido?"
    ]
    
    for exemplo in exemplos:
        print(f"Cliente: {exemplo}")
        resposta = agente.chat(exemplo)
        print(f"Agente: {resposta}")
        print()
