from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


def _get_project_root() -> Path:
    current = Path(__file__).parent
    while not (current / "uv.lock").exists() and not (current / "pyproject.toml").exists():
        if current.parent == current:
            return Path.cwd()
        current = current.parent
    return current


class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore",
    )
    OPENROUTER_API_KEY: str = ""

    # ==========================================
    # Chat
    # ==========================================

    # ==========================================
    # Agent
    # ==========================================
    AGENT_MODEL: str = "gemma-4-31b-it"

    # ==========================================
    # Extraction
    # ==========================================
    EXTRACTION_MODEL: str = "gemma-4-31b-it"
    SENTIMENT_MODEL: str = "gemma-4-31b-it"

    # ==========================================
    # RAG
    # ==========================================
    RAG_MODEL: str = "llama3.3"
    RAG_CHUNK_SIZE: int = 400
    RAG_CHUNK_OVERLAP: int = 50
    RAG_TOP_K: int = 5
    RAG_MAX_DOC_TOKENS: int = 8192
    RAG_EMBEDDING_MODEL: str = "bge-m3"
    RAG_EMBEDDING_DIM: int = 1024

    # ==========================================
    # Observability (Langfuse)
    # ==========================================
    LANGFUSE_PUBLIC_KEY: str = ""
    LANGFUSE_SECRET_KEY: str = ""
    LANGFUSE_BASE_URL: str = ""

    # ==========================================
    # File Paths
    # ==========================================
    PROJECT_ROOT: Path = _get_project_root()
    PROMPTS_DIR: str = "prompts"
    CONFIG_DIR: str = "config"
    DATA_DIR: str = "data"

    @property
    def prompts_path(self) -> Path:
        """Get absolute path to prompts directory."""
        path = Path(self.PROMPTS_DIR)
        return path if path.is_absolute() else self.PROJECT_ROOT / path

    @property
    def config_path(self) -> Path:
        """Get absolute path to config directory."""
        path = Path(self.CONFIG_DIR)
        return path if path.is_absolute() else self.PROJECT_ROOT / path

    @property
    def data_path(self) -> Path:
        """Get absolute path to data directory."""
        path = Path(self.DATA_DIR)
        return path if path.is_absolute() else self.PROJECT_ROOT / path

    @property
    def qdrant_path(self) -> Path:
        """Get absolute path to the on-disk Qdrant store."""
        return self.data_path / "qdrant"


config = Config()
