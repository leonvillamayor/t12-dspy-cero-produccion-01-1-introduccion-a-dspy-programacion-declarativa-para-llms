import dspy

qa = dspy.Predict("question -> answer")

result = qa(question="¿Qué es la entropía de Shannon?")
print(result.answer)