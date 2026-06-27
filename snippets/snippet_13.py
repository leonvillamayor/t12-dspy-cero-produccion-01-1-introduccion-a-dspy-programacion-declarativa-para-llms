cot = dspy.ChainOfThought("question -> answer")
result = cot(question="Si tengo 3 manzanas y me dan el doble, ¿cuántas tengo?")
print(result.reasoning)  # paso a paso que el modelo verbalizó
print(result.answer)     # "9"