import os
import sys
from dotenv import load_dotenv
from docx import Document
from google import genai
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================
# LOAD GEMINI API KEY
# ============================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("ERROR: GEMINI_API_KEY not found in .env file")
    sys.exit()

client = genai.Client(api_key=API_KEY)


# ============================================
# LOAD COMPANY DOCUMENT
# ============================================

def load_company_doc(file_path):

    try:
        doc = Document(file_path)
        text = ""

        for para in doc.paragraphs:
            if para.text.strip():
                text += para.text.strip() + "\n"

        return text

    except Exception as e:
        print("Error loading company document:", e)
        sys.exit()


print("Loading company document...")

company_text = load_company_doc("company_profile.docx")


# ============================================
# SPLIT TEXT INTO CHUNKS
# ============================================

def split_text(text, chunk_size=500):

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])

    return chunks


chunks = split_text(company_text)

print(f"Created {len(chunks)} text chunks.")


# ============================================
# CREATE TF-IDF SEARCH INDEX
# ============================================

vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(chunks)

print("Search index ready.")


# ============================================
# SEARCH FUNCTION (RAG RETRIEVAL)
# ============================================

def search(query, top_k=3):

    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(query_vector, tfidf_matrix)

    top_indices = similarities[0].argsort()[-top_k:][::-1]

    context = ""

    for idx in top_indices:
        context += chunks[idx] + "\n"

    return context


# ============================================
# GENERATE GEMINI RESPONSE
# ============================================

def generate_answer(query):

    context = search(query)

    prompt = f"""
You are the official AI assistant of Kalky Infracon Pvt Ltd.

Answer ONLY using the company information below.

Company Information:
{context}

User Question:
{query}

Rules:
- Answer professionally
- Be accurate
- Do not invent fake info
- Represent Kalky Infracon Pvt Ltd properly

Answer:
"""

    try:

        response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)


        return response.text

    except Exception as e:

        return f"Error generating response: {e}"


# ============================================
# CHAT LOOP
# ============================================

print("\n====================================")
print("KALKY INFRACON PVT LTD AI ASSISTANT")
print("TF-IDF RAG + Gemini AI Studio")
print("====================================")
print("Type 'exit' to quit")

while True:

    query = input("\nYou: ")

    if query.lower() == "exit":

        print("\nAssistant: Thank you for contacting Kalky Infracon Pvt Ltd.")
        break

    print("Searching company knowledge...")

    answer = generate_answer(query)

    print("\nAssistant:", answer)
