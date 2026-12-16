"""Configuración de los tests: modo mock (sin LLM ni keys), Redis falso y carpetas temporales."""

import os
import tempfile
from pathlib import Path

RAIZ = Path(__file__).parent.parent
TMP = tempfile.mkdtemp()
os.environ.update({
    "LLM_PROVIDER": "mock",
    "OPENAI_API_KEY": "",
    "DOCS_DIR": str(RAIZ / "docs"),
    "CHROMA_DIR": f"{TMP}/chroma",
    "CHECKPOINTS_DB": f"{TMP}/checkpoints.db",
    "PHOENIX_COLLECTOR_ENDPOINT": "",
})
