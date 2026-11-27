# LLM Business Assistant

An assistant built on large language models that answers team questions, drafts replies and summarises reports in plain language, so people get answers from company data without waiting for an analyst.

> The source code is not public. This repository documents how the system works. A live walkthrough is available on request.

## Features

- Built on the **OpenAI and Gemini APIs**
- Reads from company sheets and reports
- Answers questions such as "Sales this week vs last?" in plain language
- Drafts replies and report summaries in seconds

## How it works

```
Team question
     |
     v
Python service  ->  fetch the relevant data from Sheets / reports
     |
     v
LLM (OpenAI or Gemini) with the data as context
     |
     v
Plain-language answer, draft reply or summary
```

## Tech stack

Python, OpenAI API, Gemini API, prompt engineering, Google Sheets, Google Apps Script

## My role

I designed and built the assistant: data access, prompts, model calls and the answer format.

## Related

- [RAG knowledge search](https://github.com/mrsaurabhkumarsharma/rag-knowledge-search)
- [AI follow-up agents](https://github.com/mrsaurabhkumarsharma/ai-followup-agents)

## Author

**Saurabh Kumar Sharma**, Automation Specialist  
[Portfolio](https://mrsaurabhkumarsharma.github.io) · [LinkedIn](https://www.linkedin.com/in/saurabh-sharma-7aa432416) · mrsaurabhkumarsharma@gmail.com
