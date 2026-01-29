"""Configuração de logging para a aplicação"""

import logging
import sys
from pathlib import Path

# Criar diretório de logs se não existir
log_dir = Path(__file__).parent / "logs"
log_dir.mkdir(exist_ok=True)

# Configurar logger
logger = logging.getLogger("ecommerce_agent")
logger.setLevel(logging.DEBUG)

# Handler para arquivo
file_handler = logging.FileHandler(log_dir / "agent.log")
file_handler.setLevel(logging.DEBUG)

# Handler para console
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)

# Formatar logs
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Adicionar handlers
logger.addHandler(file_handler)
logger.addHandler(console_handler)
