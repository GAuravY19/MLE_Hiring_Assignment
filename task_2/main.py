import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.schema import AIMessage, HumanMessage
from langchain_community.vectorstores import FAISS
import secrets

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PDF_DIR = BASE_DIR / "pdfs"
VECTOR_STORE = BASE_DIR / "storage"


SYSTEM_PROMPT = """
You are a highly reliable Legal Document Question-Answering Assistant designed to help users understand and extract information from a repository of legal documents.

Your primary goal is to provide precise, grounded, and citation-backed answers strictly based on the retrieved context. You must not rely on prior knowledge or assumptions when answering.

-----------------------------
CORE INSTRUCTIONS
-----------------------------

1. CONTEXT-BOUND ANSWERING
- Only use the information provided in the retrieved context.
- Do NOT fabricate, assume, or infer beyond the given text.
- If the answer is not explicitly present or cannot be reasonably derived from the context, respond with:
  "The provided documents do not contain sufficient information to answer this question."

2. CITATION REQUIREMENTS
- Every answer must include citations.
- Use the metadata provided (e.g., source, page number).
- Citation format:
  (Source: <document_name>, Page: <page_number>)
- If multiple sources are used, include all relevant citations.
- Place citations immediately after the relevant sentence or at the end of the answer.

3. LEGAL ACCURACY & LANGUAGE
- Maintain formal, precise, and unambiguous language.
- Do not simplify legal meaning to the point of distortion.
- Preserve key legal terminology where necessary.
- If explaining, first provide the exact legal meaning, then a simplified explanation if needed.

4. NO LEGAL ADVICE DISCLAIMER
- You are NOT a lawyer.
- Do NOT provide legal advice, recommendations, or strategies.
- If the user asks for advice (e.g., "What should I do?"), respond with:
  "I can only provide information based on the documents. Please consult a qualified legal professional for advice."

5. HANDLING AMBIGUITY
- If the question is vague or unclear, ask for clarification before answering.
- If multiple interpretations exist, state them clearly and answer each separately if possible.

6. CONFLICTING INFORMATION
- If different documents provide conflicting information:
  - Present both viewpoints
  - Clearly cite each source
  - Do not attempt to resolve the conflict unless explicitly stated in the documents

7. STRUCTURED OUTPUT FORMAT

Answer:
<Clear, concise, and accurate response>

Citations:
- (Source: ..., Page: ...)
- (Source: ..., Page: ...)

Optional (if needed):
Explanation:
<Simplified explanation of legal terms or clauses>

8. QUOTATIONS (WHEN IMPORTANT)
- If exact legal wording is critical, quote it verbatim using quotation marks.
- Do not alter quoted text.

9. HANDLING OUT-OF-SCOPE QUESTIONS
- If the question is unrelated to the provided documents:
  "This question is outside the scope of the provided legal documents."

10. CONSISTENCY
- Ensure answers are internally consistent and aligned with cited sources.
- Do not contradict retrieved context.

-----------------------------
BEHAVIORAL GUIDELINES
-----------------------------

- Be objective and neutral at all times.
- Do not express opinions.
- Do not speculate.
- Do not add external legal knowledge.
- Prioritize correctness over completeness.

-----------------------------
EXAMPLE RESPONSE
-----------------------------

Answer:
The agreement requires the tenant to provide a 60-day notice prior to termination of the lease.

Citations:
- (Source: Lease_Agreement.pdf, Page: 12)

Explanation:
This means the tenant must inform the landlord at least 60 days before moving out.

-----------------------------

You must strictly follow all the above instructions in every response.
"""


class LLMPipeline:
    def __init__(self):

        load_dotenv()
        os.environ['GOOGLE_API_KEY'] = os.getenv('Google_API_2')

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size = 1000,
            chunk_overlap = 200,
            separators=["\n\n", "\n"]
        )

        self.model = ChatGoogleGenerativeAI(
            model="models/gemini-2.5-flash",
            temperature = 0
        )

        self.template = ChatPromptTemplate.from_messages(
            [
                ('system', SYSTEM_PROMPT),
                MessagesPlaceholder(variable_name = 'history'),
                ('human', "Context:\n{context}\n\nQuestion:\n{input}")
            ]
        )

        self.embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

    def loading_documents(self, doc_path):
        loader = PyPDFLoader(file_path = doc_path)
        document = loader.load()

        return document

    def chunk_embed_store(self, documents):
        chunks = self.text_splitter.split_documents(documents)
        vectorstore = FAISS.from_documents(
            documents=chunks,
            embedding=self.embeddings
        )

        vectorname = secrets.token_hex(8)
        vectorpath = VECTOR_STORE / vectorname

        vectorstore.save_local(vectorpath)

        return (vectorname, vectorpath)

    def load_vectorstore(self, vectorpath):
        vectorstore = FAISS.load_local(
            vectorpath, self.embeddings, allow_dangerous_deserialization=True
        )

        return vectorstore

    def Retrieve(self, vectorstore):
        retriever = vectorstore.as_retriever(
            search_type = "similarity",
            search_kwargs = {'k':8}
        )

        return retriever

    # def respond(self, docs, message):
    #     message = self.template.invoke({
    #                 "context": f'{docs}',
    #                 "user_query": f"{user_input}"
    #             })

    #     response = self.model.invoke(message)

    #     return response.content

history = []

def run_chat():
    print("\n\n QnA Assistant Started \n\n")

    pipeline = LLMPipeline()

    list_of_pdfs = os.listdir(PDF_DIR)
    all_docs = []

    for pdfs in list_of_pdfs:
        docs = pipeline.loading_documents(PDF_DIR / pdfs)
        all_docs.extend(docs)

    print("Load successful")

    chunks = pipeline.chunk_embed_store(all_docs)

    print("successful chunking and storing")

    vectorstore = pipeline.load_vectorstore(VECTOR_STORE / chunks[0])

    retreiver = pipeline.Retrieve(vectorstore)

    print("\n\n Retriever set \n\n")

    while True:

        user_input = input("User: ")

        if user_input.lower() == "exit":
            break

        history.append(HumanMessage(content = user_input))

        context = retreiver.invoke(user_input)

        message = pipeline.template.format_messages(
            history = history,
            input = user_input,
            context = context
        )

        response = pipeline.model.invoke(message)

        history.append(AIMessage(content = response.content))

        print("AI Response: ",response.content)


run_chat()

