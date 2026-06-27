import dspy
from shared.config import lm  # tu factory

dspy.configure(lm=lm)
predict = dspy.Predict("pregunta -> respuesta")
print(predict(pregunta="¿Cuál es la capital de Francia?").respuesta)