# Mentalidad "declarar signature"
class ClassifyEmail(dspy.Signature):
    """Clasifica un email como spam o ham."""
    email: str = dspy.InputField()
    label: Literal["spam", "ham"] = dspy.OutputField()

classify = dspy.Predict(ClassifyEmail)
result = classify(email=email)
label = result.label