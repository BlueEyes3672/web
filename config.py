"""Application paths and runtime settings."""

import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_DIR = BASE_DIR / "knowledge"
RULEBASE_DIR = BASE_DIR / "rulebase"
DATABASE_DIR = BASE_DIR / "database"

LAPTOPS_JSON = KNOWLEDGE_DIR / "laptops.json"
CPU_GPU_JSON = KNOWLEDGE_DIR / "cpu_gpu.json"
RULES_JSON = RULEBASE_DIR / "rules.json"

SECRET_KEY = "dev-laptop-expert-change-me"
DEBUG = True

# MySQL catalog (docker-compose defaults; override via env)
MYSQL_HOST = os.environ.get("MYSQL_HOST", "127.0.0.1")
MYSQL_PORT = int(os.environ.get("MYSQL_PORT", "3306"))
MYSQL_USER = os.environ.get("MYSQL_USER", "laptop")
MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD", "laptop")
MYSQL_DATABASE = os.environ.get("MYSQL_DATABASE", "laptop_expert")
MYSQL_SSL_CA = os.environ.get("MYSQL_SSL_CA", "")