"""Business assistant demo: answer questions, draft replies, summarise reports.

Provider-agnostic. Default provider is "mock" (offline, deterministic).
Set LLM_PROVIDER=openai or gemini plus the matching API key to use a real model.
"""
import csv, os, sys
from pathlib import Path

class MockProvider:
    def complete(self, prompt):
        return "[mock model reply] " + prompt.strip().splitlines()[-1][:200]

class OpenAIProvider:
    def complete(self, prompt):
        from openai import OpenAI  # pip install openai
        client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
        r = client.chat.completions.create(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                                           messages=[{"role": "user", "content": prompt}])
        return r.choices[0].message.content

class GeminiProvider:
    def complete(self, prompt):
        import google.generativeai as genai  # pip install google-generativeai
        genai.configure(api_key=os.environ["GEMINI_API_KEY"])
        model = genai.GenerativeModel(os.getenv("GEMINI_MODEL", "gemini-1.5-flash"))
        return model.generate_content(prompt).text

PROVIDERS = {"mock": MockProvider, "openai": OpenAIProvider, "gemini": GeminiProvider}

def get_provider(name=None):
    return PROVIDERS[name or os.getenv("LLM_PROVIDER", "mock")]()

def load_report(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def report_stats(rows):
    by_region = {}
    for r in rows:
        s = by_region.setdefault(r["region"], {"orders": 0, "revenue": 0, "complaints": 0})
        for k in s:
            s[k] += int(r[k])
    return by_region

def summarise(rows, provider):
    stats = report_stats(rows)
    lines = [f"{reg}: {s['orders']} orders, revenue {s['revenue']}, {s['complaints']} complaints"
             for reg, s in sorted(stats.items())]
    return provider.complete("Summarise this sales report in two sentences.\n" + "\n".join(lines))

def draft_reply(customer_message, provider):
    return provider.complete("Write a polite, short reply to this customer message.\n" + customer_message)

def ask(question, rows, provider):
    context = "\n".join(str(r) for r in rows)
    return provider.complete(f"Answer using only this data.\n{context}\nQuestion: {question}")

if __name__ == "__main__":
    rows = load_report(Path(__file__).parent / "data" / "reports.csv")
    p = get_provider()
    print("SUMMARY:", summarise(rows, p))
    print("REPLY:", draft_reply("My order is late, where is it?", p))
