class RAG(dspy.Module):
    def __init__(self):
        super().__init__()
        self.retrieve = dspy.Retrieve(k=3)               # módulo del propio DSPy
        self.generate = dspy.ChainOfThought(QA)          # módulo con razonamiento

    def forward(self, question):
        ctx = self.retrieve(question).passages
        return self.generate(question=question, context=ctx)