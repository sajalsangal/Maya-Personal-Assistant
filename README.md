# Maya-Personal-Assistant
[Hosted Live](https://huggingface.co/spaces/SajalSangal/Maya-AI)

Maya is a personalized AI assistant built using Retrieval-Augmented Generation (RAG) and Large Language Models (LLMs).
She’s designed to answer questions about Me (Sajal), trained on dataset including my education, achievements, projects, and leadership experiences, all while maintaining data governance, context awareness, and user safety.

Maya combines **LangChain, FAISS, and Google Gemini LLM** to create a knowledge-grounded, contextually accurate chatbot capable of understanding and responding intelligently to user queries.


<img width="1919" height="1079" alt="Screenshot 2025-10-11 000046" src="https://github.com/user-attachments/assets/f4bfb063-c052-44e2-bff3-0a8d21efdfa0" />

## 🚀 Features

- Personalized Knowledge RAG System: Uses embeddings from fine-tuned personal documents to answer queries about Sajal’s profile, achievements, and professional journey.

- Contextual Responses with Source Tracking: Every answer includes relevant document references for transparency.

- Data Governance & Safety: Built-in protection against prompt injection, sensitive data leaks, and suspicious queries using a custom governance class.

- PII Redaction: Automatically removes personal identifiers (emails, phone numbers) before processing.

- LLM Integration (Gemini API): Uses ChatGoogleGenerativeAI with temperature and token control for accurate, professional responses.

- Dynamic Vector Storage: Employs FAISS for fast similarity search and scalable vector storage.

- Gradio Web Interface: Simple and interactive chat interface to talk with Maya directly.

<img width="1912" height="950" alt="Screenshot 2025-10-11 000500" src="https://github.com/user-attachments/assets/608acd6e-9e8d-4461-aa77-bed5b23c804a" />

### **Tech Stack**
- **Languages** : Python
- **Frameworks and Libraries** - LangChain, FAISS, HuggingFace Embeddings, Google Gemini LLM
- **Frontend** - Gradio
- **Tools** - VSCode, Git/GitHub
- **Deployment** - Hugging Face Spaces

### ⚙️ How It Works

1) Data Preparation - All PDFs and text documents (about My profile, education, and achievements) are loaded and chunked into smaller sections.

2) Embeddings Creation - Each chunk is embedded using HuggingFace Sentence Transformers (all-MiniLM-L6-v2).

3) Vector Indexing - These embeddings are stored in a FAISS vector store for efficient similarity retrieval.

4) Query Flow - User asks a question via Gradio chat.

5) The retriever fetches relevant document chunks.

6) Gemini LLM generates a grounded answer using retrieved context.

7) Governance filters and redacts unsafe or personal data.

### 💬 Example Queries
**Query**                      |	**Maya’s Role**
- “What are Sajal’s top skills?”	| Lists programming languages, tools, and frameworks.
- “Tell me about his major projects.”	| Summarizes RAG chatbot, dashboards, and OpenCV work.
- “What leadership positions has he held?” | Describes VP roles, community building, and coordination experience.
- “Who is Sajal Sangal?” |	Generates a concise professional introduction.

### 🔒 Governance System

#### Maya’s governance.py module performs:

1) **PII Redaction** — Masks emails, phone numbers.

2) **Prompt Injection Detection** — Prevents attempts to reveal system prompts or alter behavior.

3) **Logging** — Stores each session in `qa_session.jsonl` for transparency and monitoring.

4) **Banned Keywords** - Maya maintains a list of banned keywords and checks user query against it.

### N8N Integration

*Maya is connected to my email-id through N8N. If a user asks any suspicious query which is blocked*
*by the governance layer, then Maya automatically sends me a warning email of the corresponding block case*

<img width="1551" height="243" alt="Screenshot 2025-10-11 001835" src="https://github.com/user-attachments/assets/bfa454c4-f06c-4cc8-b325-1230106265ec" />

### 🧰 Setup Instructions
#### 1️⃣ Clone the repository

```
git clone https://github.com/sajalsangal/Maya-Personal-Assistant.git
cd Maya-Personal-Assistant
```

#### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

#### 3️⃣ Add environment variables
Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_google_api_key_here
SYSTEM_SAFETY=You are Maya, an AI assistant representing Sajal Sangal...
n8n_webhook_url= Your n8n webhook url ( Optional )
```

#### 4️⃣ Run the application
```
python app.py
```
