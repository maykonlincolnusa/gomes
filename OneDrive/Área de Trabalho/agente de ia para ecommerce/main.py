"""Arquivo principal da aplicação"""

import sys
import os
from pathlib import Path

# Adicionar o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

from config.settings import settings
from src.agent import AgenteEcommerce


def main():
    """Função principal - inicia a aplicação"""
    print("=" * 70)
    print(f"✨ {settings.app_name} ✨".center(70))
    print("=" * 70)
    print()
    print("Agente de IA para Atendimento ao Cliente - Roupa")
    print("Digite 'sair' para finalizar a conversa\n")
    
    agente = AgenteEcommerce()
    
    while True:
        try:
            mensagem_usuario = input("Você: ").strip()
            
            if not mensagem_usuario:
                continue
            
            if mensagem_usuario.lower() == "sair":
                print("\nAgente: Obrigado por usar nosso serviço! Até logo! 👋")
                break
            
            resposta = agente.chat(mensagem_usuario)
            print(f"\nAgente: {resposta}\n")
            
        except KeyboardInterrupt:
            print("\n\nAgente: Conversa interrompida. Até logo! 👋")
            break
        except Exception as e:
            print(f"\nErro: {str(e)}")
            print("Por favor, tente novamente.\n")


def main_api():
    """Função para iniciar a API"""
    from src.api import app
    import uvicorn
    
    print(f"Iniciando API {settings.app_name}...")
    print(f"Disponível em: http://{settings.app_host}:{settings.app_port}")
    print(f"Documentação: http://{settings.app_host}:{settings.app_port}/docs")
    
    uvicorn.run(
        app,
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.app_debug
    )


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Agente de IA para E-commerce de Roupa")
    parser.add_argument(
        "--mode",
        choices=["chat", "api"],
        default="chat",
        help="Modo de execução (padrão: chat)"
    )
    
    args = parser.parse_args()
    
    if args.mode == "api":
        main_api()
    else:
        main()
