"""Script para demonstrar o funcionamento do agente"""

import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.agent import AgenteEcommerce


def demonstracao():
    """Demonstra o funcionamento do agente com exemplos"""
    
    print("╔" + "=" * 68 + "╗")
    print("║" + " Demonstração do Agente de IA para E-commerce de Roupa ".center(68) + "║")
    print("╚" + "=" * 68 + "╝")
    print()
    
    agente = AgenteEcommerce()
    
    # Exemplos de conversas
    exemplos = [
        {
            "titulo": "1️⃣  Busca de Produtos",
            "mensagens": [
                "Olá!",
                "Vocês têm camisetas disponíveis?",
                "Qual é o preço das camisetas?"
            ]
        },
        {
            "titulo": "2️⃣  Recomendações",
            "mensagens": [
                "Estou com frio, o que você recomenda?",
                "Preciso de algo para o inverno"
            ]
        },
        {
            "titulo": "3️⃣  Políticas e Informações",
            "mensagens": [
                "Qual é a política de devolução?",
                "Como funciona o frete?",
                "Vocês oferecem garantia?"
            ]
        },
        {
            "titulo": "4️⃣  Rastreamento",
            "mensagens": [
                "Como faço para rastrear meu pedido?",
                "Qual é o número do meu pedido?",
                "Rastreie o pedido PED001"
            ]
        }
    ]
    
    for secao in exemplos:
        print("\n" + secao["titulo"])
        print("-" * 70)
        
        for mensagem in secao["mensagens"]:
            print(f"\n👤 Cliente: {mensagem}")
            resposta = agente.chat(mensagem)
            print(f"🤖 Agente: {resposta}")
    
    print("\n" + "=" * 70)
    print("Demonstração concluída!")
    print("=" * 70)


if __name__ == "__main__":
    demonstracao()
