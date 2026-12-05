# Generative AI Learning: Text Preprocessing & Tokenization

Welcome to the **Generative-AI-Learning** repository! This project serves as a foundational learning guide for Natural Language Processing (NLP) and Generative AI text preprocessing workflows. Before text data can be fed into Large Language Models (LLMs) or neural networks, it must be cleaned, structured, and broken down into tokens.

This repository covers essential text-cleaning methodologies and tokenization practices using Python and the Natural Language Toolkit (NLTK).

## 📂 Repository Structure

Auto-generated AI study notes covering imports, concepts, and implementation across all notebooks and apps:

### 📄 [BOW(Bag_Of_Word).ipynb](BOW%28Bag_Of_Word%29.ipynb)
- **Key Imports & Tools:** `scikit-learn` (`CountVectorizer`), `pandas`.
- **Concept & Goal:** Demonstrates the Bag-of-Words (BoW) NLP technique by converting raw text documents into a numerical word-count matrix.
- **Implementation Steps:**
  1. Define a sample text corpus.
  2. Fit `CountVectorizer` to extract vocabulary and count token frequencies.
  3. Convert the resulting sparse matrix into a structured Pandas DataFrame.

### 📄 [Pos_&_NER.ipynb](Pos_%26_NER.ipynb)
- **Key Imports & Tools:** `nltk` (`word_tokenize`, `pos_tag`, `ne_chunk`).
- **Concept & Goal:** Demonstrates fundamental NLP processing by performing Part-of-Speech (POS) tagging and Named Entity Recognition (NER) on text using NLTK.
- **Implementation Steps:** Download NLTK models -> Tokenize input sentences into words -> Assign POS tags to tokens -> Parse entities using `ne_chunk`.

### 📄 [Text_Cleaning_Punctuation&White_Space.ipynb](Text_Cleaning_Punctuation%26White_Space.ipynb)
- **Key Imports & Tools:** `string`, `re` (Python standard libraries).
- **Concept & Goal:** Demonstrates basic NLP text preprocessing to remove punctuation, numbers, special characters, and redundant whitespace.
- **Implementation Steps:**
  1. Filter out punctuation using `string.punctuation` comprehensions.
  2. Strip non-alphabetic characters using regex (`re.sub`).
  3. Collapse multiple whitespaces using `split()` and `" ".join()`.

### 📄 [Tokenization_using_NLTK.ipynb](Tokenization_using_NLTK.ipynb)
- **Key Imports & Tools:** `nltk` (`word_tokenize`, `sent_tokenize`, `WhitespaceTokenizer`, `SpaceTokenizer`, `stopwords`).
- **Concept & Goal:** Demonstrates fundamental text tokenization strategies and stop-word removal using NLTK.
- **Implementation Steps:** Download NLTK datasets (`punkt_tab`, `stopwords`), tokenize sample text across multiple granularities (word, sentence, whitespace, character), and filter out standard English stop words.

### 📄 [Word2Vector.ipynb](Word2Vector.ipynb)
- **Key Imports & Tools:** Gensim (`Word2Vec`)
- **Concept & Goal:** Demonstrates how to train basic Word2Vec models (CBOW and Skip-Gram) to convert tokenized words into dense vector embeddings.
- **Implementation Steps:**
  1. Define a sample corpus of tokenized sentences.
  2. Train a Continuous Bag of Words (CBOW) model (`sg=0`).
  3. Train a Skip-Gram model (`sg=1`).
  4. Access and print the generated word vector for a specific token (e.g., `'sat'`).

### 📄 [apps/1.QnA_ChatBot.py](apps/1.QnA_ChatBot.py)
- **Key Imports & Tools:** `python-dotenv`, `langchain_google_genai` (`ChatGoogleGenerativeAI`, Gemini 3.5 Flash Lite).
- **Concept & Goal:** Demonstrates building a continuous CLI Q&A chatbot using LangChain's Google Gemini integration.
- **Implementation Steps:** Load API keys from environment variables, initialize the Gemini LLM with custom retries, and execute an interactive `while` loop to send user input via `llm.invoke()` until an exit keyword is entered.

### 📄 [apps/2.I_am_Groot_Chatbot.py](apps/2.I_am_Groot_Chatbot.py)
- **Key Imports & Tools:** `dotenv`, `streamlit`, `langchain_google_genai` (`ChatGoogleGenerativeAI` / Google Gemini API).
- **Concept & Goal:** Builds a stateful, interactive Q&A chatbot interface using Streamlit and Google Gemini via LangChain.
- **Implementation Steps:** Load environment variables and initialize Gemini LLM; set up session state to maintain chat history; render existing messages; capture user input via chat box; send query to the model and display the response.

### 📄 [apps/3.Basic_memory_with_Langchain.py](apps/3.Basic_memory_with_Langchain.py)
- **Key Imports & Tools:** `streamlit`, `langchain_google_genai` (`ChatGoogleGenerativeAI`), `dotenv`.
- **Concept & Goal:** Builds an interactive GUI chatbot powered by Gemini that maintains conversational context using Streamlit's session state.
- **Implementation Steps:**
  1. Initialize Gemini model (`gemini-3.5-flash-lite`) and setup UI layout.
  2. Store and render existing chat history via `st.session_state.messages`.
  3. Capture user prompt, invoke LLM with message history, and append/display the response.

### 📄 [notebooks/1_basic_langchain_with_openai.ipynb](notebooks/1_basic_langchain_with_openai.ipynb)
- **Key Imports & Tools:** `dotenv`, `os`, `langchain_google_genai` (`ChatGoogleGenerativeAI`), `langchain_groq` (`ChatGroq`).
- **Concept & Goal:** Teaches how to connect to and query different LLM providers (Google Gemini, Groq) using LangChain with basic prompts.
- **Implementation Steps:** 
  1. Load API keys from environment variables using `dotenv`.
  2. Instantiate `ChatGoogleGenerativeAI` and `ChatGroq` model instances.
  3. Query models via `.invoke()` using simple strings and structured system/user prompt tuples.

### 📄 [notebooks/2_prompt_chaining.ipynb](notebooks/2_prompt_chaining.ipynb)
- **Key Imports & Tools:** `ChatGoogleGenerativeAI`, `ChatPromptTemplate`, `StrOutputParser`, `dotenv`.
- **Concept & Goal:** Demonstrates dynamic prompt templating and constructing LCEL chains combining Gemini, output parsers, and custom functions.
- **Implementation Steps:**
  1. Initialize the Gemini LLM model.
  2. Create parameterized templates using `ChatPromptTemplate`.
  3. Pipe components into an LCEL chain (`prompts | llm | parser | custom_func`) to dynamically generate, parse, and format responses.

### 📄 [notebooks/4_structured_output.ipynb](notebooks/4_structured_output.ipynb)
- *Summary unavailable (429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 5, model: gemini-3.6-flash, description: Generate content requests per minute limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 2.999269797s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per minute limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '5'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '2s'}]}})*

### 📄 [notebooks/5_GroqAi.ipynb](notebooks/5_GroqAi.ipynb)
- *Summary unavailable (429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 5, model: gemini-3.6-flash, description: Generate content requests per minute limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 946.37287ms.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per minute limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '5'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '0s'}]}})*

### 📄 [notebooks/6.streaming_response.ipynb](notebooks/6.streaming_response.ipynb)
- **Key Imports & Tools:** `dotenv` (`load_dotenv`), `langchain_groq` (`ChatGroq`).
- **Concept & Goal:** Learn how to stream LLM responses in real time chunk-by-chunk using LangChain and Groq.
- **Implementation Steps:** Load environment variables -> Initialize `ChatGroq` with `streaming=True` -> Call `llm.stream()` -> Iterate over response chunks and print `chunks.content`.

### 📄 [preprocessing.ipynb](preprocessing.ipynb)
- **Key Imports & Tools:** `nltk`, `nltk.stem.PorterStemmer`
- **Concept & Goal:** Demonstrates basic text preprocessing by using NLTK's Porter Stemmer algorithm to reduce words to their base root forms.
- **Implementation Steps:** Instantiate the `PorterStemmer`, define a sample word list, apply stemming using a list comprehension, and output the processed stems.

## 🚀 Getting Started

### 1. Clone the Repository
Begin by cloning this repository to your local machine using git:
```bash
git clone https://github.com
cd Generative-AI-Learning
```

### 2. Set Up a Virtual Environment (Recommended)
Keep your dependencies isolated by setting up a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

### 3. Install Required Dependencies
Install Jupyter Notebook along with NLTK to interact with the code:
```bash
pip install jupyter nltk
```

### 4. Download NLTK Models
The tokenization notebooks require NLTK's pre-trained tokenization models. Run Python in your terminal and download the `punkt` dataset:
```python
import nltk
nltk.download('punkt')
```

---

## 📝 License
This project is open-source and available for educational and learning purposes.
