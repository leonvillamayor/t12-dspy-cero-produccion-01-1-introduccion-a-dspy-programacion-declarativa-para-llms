class PreguntaRespuesta(dspy.Signature):
    """Responde preguntas de forma concisa y factual."""
    question: str = dspy.InputField()
    answer: str = dspy.OutputField(desc="máximo 2 oraciones")

qa = dspy.Predict(PreguntaRespuesta)