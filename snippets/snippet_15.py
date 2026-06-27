"""
Episodio 1 · Hola mundo en DSPy
Curso "DSPy de cero a producción"

Este script es el programa mínimo viable que ejercita el camino crítico:
  1. Configurar un LM (cliente).
  2. Definir una Signature (contrato declarativo).
  3. Instanciar un Module (Predict).
  4. Ejecutarlo y leer la traza.

Requisitos previos:
  pip install dspy python-dotenv
  export OPENAI_API_KEY="sk-..."
"""

from __future__ import annotations

import os
import sys

# Carga variables de entorno desde un .env local si existe (útil en desarrollo).
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:  # python-dotenv es opcional
    pass


def build_lm() -> dspy.LM:
    """Construye el cliente LM usando el formato 'proveedor/modelo' (LiteLLM)."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        sys.exit(
            "ERROR: define la variable de entorno OPENAI_API_KEY antes de ejecutar."
        )
    # dspy.LM delega en LiteLLM; cualquier proveedor soportado funciona igual.
    return dspy.LM("openai/gpt-4o-mini", api_key=api_key, max_tokens=256)


def define_signature() -> type[dspy.Signature]:
    """
    Una Signature es un contrato declarativo: describe entradas y salidas,
    NO el prompt. DSPy se encargará de compilarlo en instrucciones para el LM.
    """

    class QA(dspy.Signature):
        """Responde preguntas de forma breve y precisa."""

        question: str = dspy.InputField(desc="Pregunta formulada por el usuario")
        answer: str = dspy.OutputField(desc="Respuesta en una sola frase")

    return QA


def run() -> None:
    lm = build_lm()
    dspy.configure(lm=lm)  # registro global: Predict lo usará por defecto.

    QA = define_signature()
    qa = dspy.Predict(QA)  # Module más simple: un único forward pass al LM.

    prediction = qa(question="¿Qué es DSPy y para qué sirve?")

    # Resultados estructurados: acceder por atributo == leer el campo de la signature.
    print("\n=== Salida ===")
    print(f"Pregunta: {prediction.question}")
    print(f"Respuesta: {prediction.answer}")

    # Inspección de la traza: la llamada exacta que DSPy envió al LM.
    print("\n=== Traza del LM ===")
    lm.inspect_history(n=1)


if __name__ == "__main__":
    import dspy  # import diferido para que el sys.exit por API key sea inmediato.

    run()