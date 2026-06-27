"""
Episodio 1 · Instalación y configuración del entorno DSPy
==========================================================

Setup reproducible para el curso "DSPy de cero a producción".
Verifica prerrequisitos, crea un entorno virtual con `uv` (o fallback
a `venv`), instala DSPy de forma pinneada y valida que todo funciona
sin filtrar credenciales.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Final

# ---------------------------------------------------------------------------
# Constantes del curso (mantener sincronizadas con el temario)
# ---------------------------------------------------------------------------
MIN_PYTHON: Final[tuple[int, int]] = (3, 10)
DSPY_VERSION: Final[str] = "2.5.43"          # versión estable al escribir este ep.
PROJECT_NAME: Final[str] = "dspy-curso"
REQUIREMENTS_TXT: Final[str] = "requirements.txt"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
class SetupError(RuntimeError):
    """Error específico del proceso de bootstrap del entorno."""


def check_python_version() -> None:
    """Falla con mensaje claro si la versión de Python es < 3.10."""
    if sys.version_info < MIN_PYTHON:
        actual = f"{sys.version_info.major}.{sys.version_info.minor}"
        requerida = ".".join(str(p) for p in MIN_PYTHON)
        raise SetupError(
            f"Python {actual} detectado. DSPy requiere >= {requerida}. "
            f"Instálalo desde https://python.org o con `uv python install {requerida}`."
        )
    print(f"✔ Python {sys.version_info.major}.{sys.version_info.minor} OK")


def has_uv() -> bool:
    """Devuelve True si `uv` está disponible en el PATH."""
    return shutil.which("uv") is not None


def create_venv(project_dir: Path) -> Path:
    """Crea un entorno virtual con `uv` si está disponible; si no, con `venv`."""
    venv_path = project_dir / ".venv"

    if has_uv():
        print("→ Creando entorno virtual con `uv` (Rust, ~10x más rápido)...")
        subprocess.run(
            ["uv", "venv", "--python", f"{MIN_PYTHON[0]}.{MIN_PYTHON[1]}", str(venv_path)],
            check=True,
        )
    else:
        print("→ `uv` no encontrado; usando `python -m venv` como fallback...")
        subprocess.run([sys.executable, "-m", "venv", str(venv_path)], check=True)

    return venv_path


def write_requirements(project_dir: Path) -> Path:
    """Genera un requirements.txt reproducible (pinneado por versión exacta)."""
    req_file = project_dir / REQUIREMENTS_TXT
    req_file.write_text(
        f"dspy=={DSPY_VERSION}\n",
        encoding="utf-8",
    )
    print(f"✔ {REQUIREMENTS_TXT} escrito con dspy=={DSPY_VERSION}")
    return req_file


def install_dependencies(venv_path: Path, req_file: Path) -> None:
    """Instala DSPy dentro del venv. Prefiere `uv pip`; cae a `pip` si no hay `uv`."""
    # En Windows el ejecutable del venv está en Scripts/, en *nix en bin/
    bin_dir = "Scripts" if os.name == "nt" else "bin"
    python_exe = venv_path / bin_dir / ("python.exe" if os.name == "nt" else "python")

    if has_uv():
        print(f"→ Instalando dependencias con `uv pip` (dspy=={DSPY_VERSION})...")
        subprocess.run(
            ["uv", "pip", "install", "--python", str(python_exe), "-r", str(req_file)],
            check=True,
        )
    else:
        print(f"→ Instalando dependencias con `pip` (dspy=={DSPY_VERSION})...")
        subprocess.run(
            [str(python_exe), "-m", "pip", "install", "--upgrade", "pip"],
            check=True,
        )
        subprocess.run(
            [str(python_exe), "-m", "pip", "install", "-r", str(req_file)],
            check=True,
        )


def smoke_test_imports() -> None:
    """Importa DSPy y muestra su versión para confirmar la instalación."""
    try:
        import dspy  # type: ignore[import-not-found]
    except ImportError as exc:
        raise SetupError(
            "DSPy no se pudo importar. Revisa que el venv esté activado."
        ) from exc

    version = getattr(dspy, "__version__", "desconocida")
    print(f"✔ dspy {version} importado correctamente")

    # Verificación opcional de API moderna (clients / adapters / modules)
    expected_apis = ("LM", "Predict", "Signature")
    missing = [api for api in expected_apis if not hasattr(dspy, api)]
    if missing:
        raise SetupError(f"Submódulos DSPy faltantes: {missing}. ¿Versión correcta?")
    print(f"✔ APIs núcleo disponibles: {', '.join(expected_apis)}")


def configure_lm_safely() -> None:
    """
    Configura un LM usando variables de entorno. NO hardcodeamos claves.
    Si no hay clave configurada, lo告知mos al alumno en lugar de fallar.
    """
    import dspy  # type: ignore[import-not-found]

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print(
            "ℹ OPENAI_API_KEY no definida; saltando configuración de LM.\n"
            "  Más adelante en el curso veremos cómo cargar claves desde .env."
        )
        return

    # dspy.LM es el cliente unificado en DSPy 2.5+
    lm = dspy.LM(model="openai/gpt-4o-mini", api_key=api_key, max_tokens=256)
    dspy.configure(lm=lm)
    print("✔ dspy.LM configurado (openai/gpt-4o-mini)")


# ---------------------------------------------------------------------------
# Orquestador
# ---------------------------------------------------------------------------
def bootstrap() -> None:
    project_dir = Path.cwd() / PROJECT_NAME
    project_dir.mkdir(exist_ok=True)
    print(f"\n=== Bootstrap del entorno DSPy en {project_dir} ===\n")

    check_python_version()
    venv_path = create_venv(project_dir)
    req_file = write_requirements(project_dir)
    install_dependencies(venv_path, req_file)

    print("\n=== Validación ===\n")
    smoke_test_imports()
    configure_lm_safely()

    print(
        "\n🎉 Entorno listo. Para activarlo:\n"
        f"   source {venv_path}/bin/activate   # Linux/macOS\n"
        f"   {venv_path}\\Scripts\\activate     # Windows\n"
    )


if __name__ == "__main__":
    try:
        bootstrap()
    except SetupError as err:
        print(f"\n✖ Error de setup: {err}", file=sys.stderr)
        sys.exit(1)
    except subprocess.CalledProcessError as err:
        print(f"\n✖ Comando externo falló (rc={err.returncode}): {err.cmd}", file=sys.stderr)
        sys.exit(err.returncode or 1)