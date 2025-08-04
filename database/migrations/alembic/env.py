from logging.config import fileConfig
import os
import sys

# Add project root to sys.path
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.append(BASE_DIR)

from sqlalchemy import engine_from_config, pool
from alembic import context

# ✅ Correct import of Base
from src.models.database import Base
from src import models  # ensure all models are loaded

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata
