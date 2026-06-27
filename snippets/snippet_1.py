# El "string template hell"
PROMPT_V3 = """You are an expert invoice extractor.
Extract line items from the invoice below.
Think step by step. Be precise. Output JSON only.
If a field is missing, use null. Don't hallucinate.
Invoice:
{invoice_text}
"""

PROMPT_V4 = """Eres un extractor experto de facturas.
Piensa paso a paso antes de responder.
Devuelve SOLO JSON válido con esta forma: {...}
No inventes datos. Si falta un campo, null.
Factura:
{invoice_text}
"""