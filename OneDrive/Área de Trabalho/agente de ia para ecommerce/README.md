# Agente de IA para E-commerce de Roupa

Um agente inteligente para atendimento ao cliente em lojas de roupas online, construído com Python e o framework Agno.

## 🎯 Funcionalidades

- ✅ **Busca de Produtos**: Procure por categoria, cor ou estilo
- ✅ **Detalhes de Produtos**: Obtenha informações completas sobre itens
- ✅ **Recomendações Personalizadas**: O agente recomenda produtos baseado em preferências
- ✅ **Rastreamento de Pedidos**: Acompanhe seus pedidos em tempo real
- ✅ **Políticas da Loja**: Informações sobre devolução, frete, garantia, etc.
- ✅ **Atendimento 24/7**: Disponível sempre para ajudar

## 📋 Estrutura do Projeto

```
agente de ia para ecommerce/
├── src/
│   ├── __init__.py           # Inicialização do pacote
│   ├── agent.py              # Agente principal
│   ├── tools.py              # Ferramentas e integração
│   └── api.py                # API REST com FastAPI
├── config/
│   ├── __init__.py
│   └── settings.py           # Configurações
├── data/
│   └── (dados e arquivos adicionais)
├── tests/
│   └── (testes unitários)
├── main.py                   # Ponto de entrada
├── requirements.txt          # Dependências
├── .env.example              # Exemplo de variáveis de ambiente
└── README.md                 # Este arquivo
```

## 🚀 Como Começar

### 1. Pré-requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)

### 2. Instalação

#### Clone ou baixe o projeto:
```bash
cd "agente de ia para ecommerce"
```

#### Crie um ambiente virtual (recomendado):
```bash
# No Windows
python -m venv venv
venv\Scripts\activate

# No macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Instale as dependências:
```bash
pip install -r requirements.txt
```

### 3. Configuração

#### Copie o arquivo `.env.example` para `.env`:
```bash
cp .env.example .env
```

#### Configure as variáveis de ambiente:
```env
# Adicione sua chave de API OpenAI
OPENAI_API_KEY=sua_chave_api_aqui
OPENAI_MODEL=gpt-4o-mini

# Outras configurações (opcional)
APP_PORT=8000
APP_DEBUG=True
```

## 🎮 Modo de Uso

### Modo Chat Interativo

```bash
python main.py --mode chat
```

Exemplo de interação:
```
Você: Olá!
Agente: Olá! Bem-vindo à Fashion Store! 👋
Como posso ajudar você hoje?

Você: Vocês têm camisetas?
Agente: Encontrei 1 produto(s) da categoria 'camisetas':
- Camiseta Básica Branca: R$ 49.90

Você: Qual é a política de devolução?
Agente: Sobre devolução:
Aceitamos devoluções em até 30 dias após a compra...
```

### Modo API REST

```bash
python main.py --mode api
```

A API estará disponível em: `http://localhost:8000`

#### Documentação Interativa:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

#### Exemplos de Requisições:

**Chat com o agente:**
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"texto": "Vocês têm camisetas?"}'
```

**Listar produtos:**
```bash
curl "http://localhost:8000/produtos?categoria=camisetas"
```

**Obter detalhes de um produto:**
```bash
curl "http://localhost:8000/produtos/1"
```

**Rastrear pedido:**
```bash
curl "http://localhost:8000/pedidos/PED001"
```

**Obter recomendações:**
```bash
curl "http://localhost:8000/recomendacoes?preferencia=roupa+para+o+frio"
```

## 🛠️ Ferramentas Disponíveis

O agente tem acesso às seguintes ferramentas:

### 1. `buscar_produtos(categoria, cor)`
Busca produtos no catálogo

**Exemplo:**
```python
buscar_produtos(categoria="camisetas", cor="preto")
```

### 2. `obter_detalhes_produto(id_produto)`
Obtém informações completas de um produto

**Exemplo:**
```python
obter_detalhes_produto("1")
```

### 3. `rastrear_pedido(id_pedido)`
Rastreia um pedido

**Exemplo:**
```python
rastrear_pedido("PED001")
```

### 4. `obter_politica(tipo)`
Obtém informações sobre políticas (devolução, frete, garantia, trocas, pagamento)

**Exemplo:**
```python
obter_politica("devolucao")
```

### 5. `recomendar_produtos(preferencia)`
Recomenda produtos baseado em preferências

**Exemplo:**
```python
recomendar_produtos("roupa para frio")
```

## 📦 Produtos Disponíveis

O catálogo inclui:

1. **Camiseta Básica Branca** - R$ 49.90
   - Cores: branco, preto, cinza
   - Tamanhos: P, M, G, GG

2. **Calça Jeans Premium** - R$ 129.90
   - Cores: azul escuro, azul claro, preto
   - Tamanhos: P, M, G, GG

3. **Blusa de Inverno Aconchegante** - R$ 89.90
   - Cores: cinza, vinho, preto
   - Tamanhos: P, M, G

4. **Shorts Jeans Casual** - R$ 69.90
   - Cores: azul, preto
   - Tamanhos: P, M, G, GG

5. **Vestido Social Elegante** - R$ 199.90
   - Cores: preto, marrom, vinho
   - Tamanhos: P, M, G

## 🔄 Fluxo de Conversação

O agente segue um fluxo inteligente:

1. **Compreensão**: Analisa a mensagem do usuário
2. **Seleção de Ferramentas**: Escolhe as ferramentas apropriadas
3. **Execução**: Executa as ferramentas para obter dados
4. **Resposta**: Formata uma resposta amigável e útil

## 📊 Exemplo de Resposta da API

```json
{
  "texto_resposta": "Encontrei 1 produto(s) da categoria 'camisetas':\n- Camiseta Básica Branca: R$ 49.90",
  "ferramentas_usadas": ["buscar_produtos"],
  "dados_obtidos": [
    {
      "categoria": "camisetas",
      "produtos": [
        {
          "id": "1",
          "nome": "Camiseta Básica Branca",
          "preco": 49.9,
          "cores": ["branco", "preto", "cinza"],
          "tamanhos": ["P", "M", "G", "GG"],
          "em_estoque": true
        }
      ]
    }
  ]
}
```

## 🔧 Desenvolvimento Futuro

Melhorias planejadas:

- [ ] Integração com banco de dados real (PostgreSQL)
- [ ] Autenticação e autorização de usuários
- [ ] Histórico de conversas persistente
- [ ] Integração com sistemas de pagamento
- [ ] Processamento de imagens para recomendação visual
- [ ] Análise de sentimento para avaliação de satisfação
- [ ] Multi-idioma
- [ ] Integração com WhatsApp/Telegram
- [ ] Dashboard de analytics

## 📝 Testes

Para executar os testes:

```bash
python -m pytest tests/ -v
```

## 🐛 Troubleshooting

### Erro: "OPENAI_API_KEY não está definida"
- Certifique-se de que o arquivo `.env` existe e contém sua chave de API

### Erro: "Módulo agno não encontrado"
- Execute: `pip install -r requirements.txt` novamente

### A API não inicia
- Verifique se a porta 8000 está disponível
- Tente usar uma porta diferente: `APP_PORT=8001`

## 📄 Licença

Este projeto está sob a licença MIT. Veja LICENSE para mais detalhes.

## 👨‍💻 Autor

Desenvolvido como solução de IA para e-commerce de roupa.

## 📞 Suporte

Para mais informações ou suporte, entre em contato com o desenvolvimento.

---

**Versão**: 1.0.0  
**Última Atualização**: Janeiro 2025
