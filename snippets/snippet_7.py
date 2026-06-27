import dspy

# Opción A: OpenAI (gpt-4o-mini por defecto razonable para empezar)
lm = dspy.LM("openai/gpt-4o-mini")
dspy.configure(lm=lm)

# Opción B: Anthropic
lm = dspy.LM("anthropic/claude-3-5-sonnet-20241022")
dspy.configure(lm=lm)

# Opción C: modelo local con Ollama
lm = dspy.LM("ollama_chat/llama3.1", api_base="http://localhost:11434")
dspy.configure(lm=lm)