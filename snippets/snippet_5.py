class QA(dspy.Signature):
    """Responde con precisión y cita el contexto."""
    question: str = dspy.InputField()
    context: list[str] = dspy.InputField()
    answer: str = dspy.OutputField()

# Internamente, el ChatAdapter construye algo como:
# System: "Responde con precisión y cita el contexto."
# User:   {question: "...", context: [...]}
# Schema: {answer: string}