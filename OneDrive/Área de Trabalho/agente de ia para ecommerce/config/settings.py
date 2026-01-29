import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    """Configurações da aplicação"""
    
    # Modelo de IA
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    
    # Aplicação
    app_name: str = os.getenv("APP_NAME", "Agente IA E-commerce Roupa")
    app_debug: bool = os.getenv("APP_DEBUG", "True").lower() == "true"
    app_port: int = int(os.getenv("APP_PORT", "8000"))
    app_host: str = os.getenv("APP_HOST", "0.0.0.0")
    
    # Database
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///ecommerce.db")
    
    # Logs
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    
    class Config:
        env_file = ".env"


settings = Settings()
