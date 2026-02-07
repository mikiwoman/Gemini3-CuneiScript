# Gemini3-CuneiScript
AI-powered scientific analyzer for deciphering and translating Old Assyrian cuneiform archives using Gemini 3 Flash.
# 🏛️ CuneiScript: Gemini 3 AI Archaeologist

**CuneiScript** is a next-generation scientific analyzer built for the **Gemini 3 Hackathon**. It automates the decipherment, normalization, and translation of ancient Old Assyrian archives (20th–19th centuries BC).

## 🌟 The Challenge
Ancient Near Eastern archives consist of thousands of fragmented clay tablets. Traditional decipherment is slow and requires decades of expertise. CuneiScript uses **Gemini 3 Flash** to process these archives at scale, providing linguistically grounded translations.

## 🛠️ How it Works (Gemini 3 Integration)
We leverage the multimodal and reasoning capabilities of **Gemini 3 Flash** through:
- **System Instructions:** A specialized expert persona that maintains scribal notations and enforces lexical accuracy.
- **Structured Output (JSON):** The model doesn't just translate; it tokenizes and normalizes Akkadian lexemes for database integration.
- **Context Window:** Processing extensive lexicons (`OA_Lexicon_eBL`) alongside raw transliterations to prevent hallucinations.

## 📊 Example Output
As shown in our prototype, the model correctly identifies and normalizes financial transactions:
- **Input:** `10 gín kù-babbar`
- **Normalization:** `šiqlū` (shekels), `kaspum` (silver)
- **Output:** Structured JSON with morphological analysis.

## 🚀 Future Vision
Integrating **Gemini 3's Multimodal features** to analyze raw CT scans and 3D renders of tablets to identify stylus impressions invisible to the human eye.
