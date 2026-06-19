"""
config.py — Central configuration for Student Performance System.

Part of: Master Plan for ML Job — Phase 3 Project 1
"""

import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

logger = logging.getLogger(__name__)

# Project root is two levels up from this file
# src/config.py → src/ → student_performance_system/
_SRC_DIR     = Path(__file__).parent
PROJECT_ROOT = _SRC_DIR.parent


@dataclass
class PathConfig:
    """All project paths — computed from project root."""
    project_root:   Path = PROJECT_ROOT
    data_raw:       Path = field(init=False)
    data_processed: Path = field(init=False)
    models_dir:     Path = field(init=False)
    logs_dir:       Path = field(init=False)

    def __post_init__(self):
        self.data_raw       = self.project_root / "data" / "raw"
        self.data_processed = self.project_root / "data" / "processed"
        self.models_dir     = self.project_root / "models"
        self.logs_dir       = self.project_root / "logs"
        for path in [self.data_raw, self.data_processed,
                     self.models_dir, self.logs_dir]:
            path.mkdir(parents=True, exist_ok=True)
        logger.debug(f"Project root: {self.project_root}")


@dataclass
class DataConfig:
    """Data parameters."""
    test_size:               float     = 0.20
    random_state:            int       = 42
    missing_threshold:       float     = 0.30
    target_column:           str       = "at_risk"
    student_id_column:       str       = "student_id"
    feature_columns:         List[str] = field(default_factory=list)


@dataclass
class ModelConfig:
    """Model hyperparameters."""
    n_estimators:  int = 100
    max_features:  int = 6
    max_depth:     int = None
    random_state:  int = 42


@dataclass
class AppConfig:
    """Master config — bundles all sub-configs."""
    paths: PathConfig = field(default_factory=PathConfig)
    data:  DataConfig = field(default_factory=DataConfig)
    model: ModelConfig = field(default_factory=ModelConfig)


# Single instance — import this everywhere
config = AppConfig()