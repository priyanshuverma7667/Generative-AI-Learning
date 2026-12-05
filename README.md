# Generative AI Learning: Text Preprocessing & Tokenization

Welcome to the **Generative-AI-Learning** repository! This project serves as a foundational learning guide for Natural Language Processing (NLP) and Generative AI text preprocessing workflows. Before text data can be fed into Large Language Models (LLMs) or neural networks, it must be cleaned, structured, and broken down into tokens.

This repository covers essential text-cleaning methodologies and tokenization practices using Python and the Natural Language Toolkit (NLTK).

## 📂 Repository Structure

Auto-generated AI study notes covering imports, concepts, and implementation across all notebooks and apps:

### 📄 [BOW(Bag_Of_Word).ipynb](BOW%28Bag_Of_Word%29.ipynb)
- **Key Imports & Tools:** `CountVectorizer` (`sklearn`), `pandas`.
- **Concept & Goal:** Teaches the Bag of Words (BoW) NLP technique by converting a raw text corpus into a numerical term-frequency matrix.
- **Implementation Steps:** 
  1. Define a sample text corpus.
  2. Fit and transform the text using `CountVectorizer` to generate word counts.
  3. Convert the sparse matrix into a `pandas` DataFrame using extracted feature names.

### 📄 [Pos_&_NER.ipynb](Pos_%26_NER.ipynb)
- **Key Imports & Tools:** `nltk` (`word_tokenize`, `pos_tag`, `ne_chunk`).
- **Concept & Goal:** Demonstrates fundamental NLP processing by performing Part-of-Speech (POS) tagging and Named Entity Recognition (NER) on raw text.
- **Implementation Steps:** 
  1. Download NLTK corpora/models and tokenize input sentences.
  2. Generate grammatical POS tags for tokens using `pos_tag`.
  3. Extract named entities from tagged tokens using `ne_chunk`.

### 📄 [Text_Cleaning_Punctuation&White_Space.ipynb](Text_Cleaning_Punctuation%26White_Space.ipynb)
- **Key Imports & Tools:** Python `string`, `re` (Regex), standard string methods (`split`, `join`).
- **Concept & Goal:** Teaches fundamental NLP text cleaning by stripping punctuation, special characters, numbers, and redundant whitespaces.
- **Implementation Steps:** 
  1. Remove punctuation using list comprehension filtered against `string.punctuation`.
  2. Filter out non-alphabetical characters and digits using `re.sub(r'[^A-Za-z\s]', '', text)`.
  3. Normalize extra whitespaces using `" ".join(text.split())`.

### 📄 [Tokenization_using_NLTK.ipynb](Tokenization_using_NLTK.ipynb)
- **Key Imports & Tools:** `nltk` (`word_tokenize`, `sent_tokenize`, `WhitespaceTokenizer`, `SpaceTokenizer`, `stopwords`).
- **Concept & Goal:** Demonstrates basic NLP text tokenization techniques and stop-word removal using the NLTK library.
- **Implementation Steps:**
  1. Download required NLTK datasets (`punkt_tab`, `stopwords`).
  2. Tokenize text using word, sentence, whitespace, space, and character-level splitters.
  3. Filter out common English stop words from tokenized text.

### 📄 [Word2Vector.ipynb](Word2Vector.ipynb)
- **Key Imports & Tools:** `gensim` (`Word2Vec`).
- **Concept & Goal:** Demonstrates how to train custom word embeddings using Continuous Bag of Words (CBOW) and Skip-Gram Word2Vec architectures.
- **Implementation Steps:**
  1. Define tokenized sample sentences.
  2. Train a CBOW model (`sg=0`) and extract a target word vector.
  3. Train a Skip-Gram model (`sg=1`) and extract the corresponding word vector.

### 📄 [apps/1.QnA_ChatBot.py](apps/1.QnA_ChatBot.py)
- **Key Imports & Tools:** `dotenv`, `langchain_google_genai` (`ChatGoogleGenerativeAI`), Google Gemini API.
- **Concept & Goal:** Builds a basic interactive CLI Q&A chatbot using LangChain and Google's Gemini LLM.
- **Implementation Steps:** 
  1. Load environment variables for API keys.
  2. Instantiate `ChatGoogleGenerativeAI` with model configurations.
  3. Run a `while` loop to accept user prompts, handle exit keywords, invoke the model, and print responses.

### 📄 [apps/2.I_am_Groot_Chatbot.py](apps/2.I_am_Groot_Chatbot.py)
- **Key Imports & Tools:** `dotenv`, `streamlit`, `langchain_google_genai` (`ChatGoogleGenerativeAI`).
- **Concept & Goal:** Demonstrates building an interactive, stateful Q&A chatbot web application using Streamlit, LangChain, and Google Gemini.
- **Implementation Steps:** 
  1. Initialize Gemini LLM and set up Streamlit session state for chat history.
  2. Render prior conversation messages in the UI.
  3. Capture user input via `st.chat_input`, invoke the LLM, and append responses to session history.

### 📄 [apps/3.Basic_memory_with_Langchain.py](apps/3.Basic_memory_with_Langchain.py)
- **Key Imports & Tools:** `streamlit`, `langchain_google_genai` (`ChatGoogleGenerativeAI`), `dotenv`.
- **Concept & Goal:** Builds an interactive Streamlit chatbot powered by Google Gemini, maintaining simple conversational memory using Streamlit's session state.
- **Implementation Steps:**
  1. Initialize Gemini LLM and Streamlit chat UI.
  2. Load and render existing chat history from `st.session_state.messages`.
  3. Capture new user input, append to history, invoke the LLM with full context, and render/store the response.

### 📄 [notebooks/1_basic_langchain_with_openai.ipynb](notebooks/1_basic_langchain_with_openai.ipynb)
- *Summary unavailable (429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 12h27m50.439006973s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '44870s'}]}})*

### 📄 [notebooks/2_prompt_chaining.ipynb](notebooks/2_prompt_chaining.ipynb)
- *Summary unavailable (429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 12h27m37.345090587s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'model': 'gemini-3.6-flash', 'location': 'global'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '44857s'}]}})*

### 📄 [notebooks/4_structured_output.ipynb](notebooks/4_structured_output.ipynb)
- **Key Imports & Tools:** LangChain (`ChatGoogleGenerativeAI`), Pydantic (`BaseModel`, `Field`), `dotenv`, `typing.List`.
- **Concept & Goal:** Demonstrates extracting validated, strongly-typed Python objects from unstructured text using Pydantic schemas in LangChain.
- **Implementation Steps:**
  1. Initialize Gemini model.
  2. Define target data schemas using Pydantic's `BaseModel`.
  3. Bind schemas to the LLM via `with_structured_output()`.
  4. Invoke model and convert outputs to dictionaries using `model_dump()`.

### 📄 [notebooks/5_GroqAi.ipynb](notebooks/5_GroqAi.ipynb)
- *Summary unavailable (429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 12h27m0.948044759s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '44820s'}]}})*

### 📄 [notebooks/6.streaming_response.ipynb](notebooks/6.streaming_response.ipynb)
- **Key Imports & Tools:** `dotenv` (`load_dotenv`), `langchain_groq` (`ChatGroq`).
- **Concept & Goal:** Demonstrates real-time token streaming of LLM responses using LangChain and Groq.
- **Implementation Steps:** Load environment variables, initialize `ChatGroq` with `streaming=True`, invoke `llm.stream()`, and loop through chunks to print text continuously.

### 📄 [preprocessing.ipynb](preprocessing.ipynb)
- **Key Imports & Tools:** `nltk`, `nltk.stem.PorterStemmer`
- **Concept & Goal:** Demonstrates basic NLP text preprocessing by stemming words to reduce them to their root forms.
- **Implementation Steps:** 
  1. Instantiate NLTK's `PorterStemmer`.
  2. Define a list of sample words.
  3. Apply the stemmer across the word list via list comprehension and print the stems.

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
