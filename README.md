# 🧾 AI Invoice & Receipt Intelligence Parser

An enterprise-grade multimodal data pipeline that extracts structured financial insights from unstructured invoice and receipt images. Built using Python, Streamlit, and the Google Gemini 2.5 Flash model.

## 🚀 System Architecture

The application processes documents through a multi-stage transformation pipeline:
1. **Multimodal Ingestion:** Accepts image streams (`.png`, `.jpg`, `.jpeg`) via a Streamlit interface and decodes them into raw pixel matrices using the Pillow library.
2. **Deterministic Schema Enforcement:** Uses advanced prompt engineering to constrain the AI model's output to a strict, predictable nested JSON blueprint.
3. **Relational Flattening:** Parses the nested JSON payload using Pandas (`json_normalize`), dynamically mapping top-level invoice metadata across individual itemized rows to generate a clean accounting ledger.
4. **Data Portability:** Converts the in-memory data grid to a standardized CSV format for instant download and external Excel auditing.

## 🛠️ Tech Stack

* **Frontend UI:** Streamlit
* **AI Engine:** Google Gemini API (`gemini-2.5-flash`)
* **Core Imaging:** Pillow (PIL)
* **Data Manipulation:** Pandas
* **Environment Security:** Python-dotenv

