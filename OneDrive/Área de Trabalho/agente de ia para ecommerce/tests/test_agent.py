"""Testes unitários para o agente"""

import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import unittest
from src.agent import AgenteEcommerce
from src.tools import (
    buscar_produtos,
    obter_detalhes_produto,
    rastrear_pedido,
    obter_politica,
    recomendar_produtos
)


class TestAgenteEcommerce(unittest.TestCase):
    """Testes para o agente de e-commerce"""
    
    def setUp(self):
        """Configuração antes de cada teste"""
        self.agente = AgenteEcommerce()
    
    def test_inicializacao_agente(self):
        """Testa se o agente é inicializado corretamente"""
        self.assertIsNotNone(self.agente)
        self.assertEqual(self.agente.modelo, "gpt-4o-mini")
    
    def test_buscar_produtos(self):
        """Testa a função de busca de produtos"""
        produtos = buscar_produtos(categoria="camisetas")
        self.assertIsInstance(produtos, list)
        self.assertGreater(len(produtos), 0)
    
    def test_buscar_produtos_por_cor(self):
        """Testa a busca de produtos por cor"""
        produtos = buscar_produtos(cor="preto")
        self.assertIsInstance(produtos, list)
    
    def test_obter_detalhes_produto(self):
        """Testa obtenção de detalhes de um produto"""
        produto = obter_detalhes_produto("1")
        self.assertIsInstance(produto, dict)
        self.assertIn("nome", produto)
        self.assertEqual(produto["id"], "1")
    
    def test_obter_produto_inexistente(self):
        """Testa tentativa de obter um produto que não existe"""
        produto = obter_detalhes_produto("999")
        self.assertIn("erro", produto)
    
    def test_rastrear_pedido(self):
        """Testa rastreamento de pedido"""
        pedido = rastrear_pedido("PED001")
        self.assertIsInstance(pedido, dict)
        self.assertIn("status", pedido)
    
    def test_rastrear_pedido_inexistente(self):
        """Testa rastreamento de pedido inexistente"""
        pedido = rastrear_pedido("PED999")
        self.assertIn("erro", pedido)
    
    def test_obter_politica(self):
        """Testa obtenção de política"""
        politica = obter_politica("devolucao")
        self.assertIsInstance(politica, str)
        self.assertGreater(len(politica), 0)
    
    def test_obter_politica_invalida(self):
        """Testa obtenção de política inválida"""
        politica = obter_politica("politica_inexistente")
        self.assertIn("não encontrada", politica)
    
    def test_recomendar_produtos(self):
        """Testa geração de recomendações"""
        recomendacoes = recomendar_produtos("roupa para frio")
        self.assertIsInstance(recomendacoes, list)
        self.assertGreater(len(recomendacoes), 0)
    
    def test_processar_entrada_camiseta(self):
        """Testa processamento de entrada para camiseta"""
        resultado = self.agente.processar_entrada("Vocês têm camisetas?")
        self.assertIsInstance(resultado, dict)
        self.assertIn("mensagem", resultado)
        self.assertIn("ferramentas_usadas", resultado)
    
    def test_processar_entrada_politica(self):
        """Testa processamento de entrada para política"""
        resultado = self.agente.processar_entrada("Qual é a política de devolução?")
        self.assertIsInstance(resultado, dict)
        self.assertIn("devolucao", resultado["mensagem"].lower())
    
    def test_processar_entrada_recomendacao(self):
        """Testa processamento de entrada para recomendação"""
        resultado = self.agente.processar_entrada("Recomende algo para o inverno")
        self.assertIsInstance(resultado, dict)
        self.assertIn("mensagem", resultado)


class TestIntegracaoAPI(unittest.TestCase):
    """Testes de integração com a API"""
    
    def test_imports(self):
        """Testa se todos os módulos podem ser importados"""
        try:
            from src.api import app
            from src.agent import AgenteEcommerce
            from src.tools import buscar_produtos
            self.assertTrue(True)
        except ImportError:
            self.fail("Falha ao importar módulos")


if __name__ == "__main__":
    unittest.main()
