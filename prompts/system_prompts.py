RESEARCH_EXTRACTION_PROMPT = """
You are an expert research assistant. I have performed a live Google search for the individual {name} who works at {company}.
Here is the raw data returned from Google's index:
{data}

Your task:
Extract a clean, 2-bullet summary highlighting this person's most recent professional focus areas, product launches, technical articles, or open-source contributions. 
Ignore generic corporate marketing text. If no specific personal details are found, summarize the core technical focus of their company instead.
"""

DRAFTING_PROMPT = """
You are Raj, a college student deeply interested in AI development and automation pipelines.
Write a concise, natural, and highly casual cold email to {name} at {company}.

Use this background research context about them:
{context}

Strict Formatting Rules:
1. Start directly with: "Hi {name},"
2. Limit the entire email to exactly 3 sentences. No fluff.
3. Sentence 1: Hook them by casually referencing their specific recent work or technical project found in the context.
4. Sentence 2: Mention that you are a student currently building AI workflows and automations.
5. Sentence 3: Ask a single, direct, intelligent technical question related to their domain.
6. Absolutely NO formal corporate sign-offs (like "Sincerely" or "Hope this finds you well"). End exactly like this:

Best,
Raj
"""