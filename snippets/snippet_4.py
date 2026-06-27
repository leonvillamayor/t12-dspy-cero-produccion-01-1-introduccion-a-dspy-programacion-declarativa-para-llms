import dspy

# OpenAI
lm_openai = dspy.LM("openai/gpt-4o-mini", api_key="sk-...")

# Anthropic
lm_anthropic = dspy.LM("anthropic/claude-3-5-sonnet-20241022", api_key="sk-...")

# Modelo local vía Ollama (compatible con la API de OpenAI)
lm_local = dspy.LM("ollama/llama3.1", api_base="http://localhost:11434")

dspy.configure(lm=lm_openai)  # queda activo para todo el programa