import os
import random
import uuid
import streamlit as st

from dotenv import load_dotenv
from pypdf import PdfReader

from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI


load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_KEY")
index_name = "academic-documents"


client = SearchClient(
    endpoint=endpoint,
    index_name=index_name,
    credential=AzureKeyCredential(key)
)

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2
)


st.set_page_config(page_title="DocBuddy 🤖", page_icon="🤖", layout="wide")


# ------------------ STYLING ------------------

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#f9c5d1,#9795ef);
}

/* center container */

.main-container{
display:flex;
flex-direction:column;
justify-content:center;
align-items:center;
text-align:center;
margin-top:120px;
}

/* glass card */

.glass{
background: rgba(255,255,255,0.20);
border-radius:24px;
padding:50px 40px;
backdrop-filter: blur(14px);
box-shadow:0 10px 35px rgba(0,0,0,0.18);
width:700px;
max-width:90%;
margin:auto;
}

/* title */

.title{
font-size:70px;
font-weight:800;
color:white;
animation: floatText 3s ease-in-out infinite;
text-shadow: 2px 2px 8px rgba(0,0,0,0.2);
}

/* floating animation */

@keyframes floatText{
0%{transform:translateY(0px);}
50%{transform:translateY(-10px);}
100%{transform:translateY(0px);}
}

/* subtitle */

.subtitle{
font-size:22px;
color:white;
margin-top:10px;
}

/* result box */

.result-box{
background:white;
padding:20px;
border-radius:18px;
box-shadow:0 6px 18px rgba(0,0,0,0.15);
margin-top:15px;
color:black;
font-size:16px;
}

</style>
""", unsafe_allow_html=True)


# ------------------ SESSION ------------------

if "page" not in st.session_state:
    st.session_state.page = "home"

if "doc_id" not in st.session_state:
    st.session_state.doc_id = None

if "file_name" not in st.session_state:
    st.session_state.file_name = None


# ------------------ HOME PAGE ------------------

if st.session_state.page == "home":

    st.markdown("""
    <div class="main-container">
        <div class="glass">
            <div class="title">🤖 DocBuddy</div>
            <div class="subtitle">Hi! I’m DocBuddy — your smart document assistant.</div>
            <div class="subtitle">Upload a PDF and ask me anything!</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1.5,2,1.5])

    with c2:
        if st.button("🚀 Start with DocBuddy", use_container_width=True):
            st.session_state.page = "assistant"
            st.rerun()


# ------------------ ASSISTANT PAGE ------------------

elif st.session_state.page == "assistant":

    st.title("📚 DocBuddy Assistant")

    uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])


    if uploaded_file is not None:

        if st.session_state.file_name != uploaded_file.name:

            reader = PdfReader(uploaded_file)

            text = ""

            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text

            doc_id = str(uuid.uuid4()).replace("-","_")

            doc = {
                "id": doc_id,
                "content": text
            }

            client.upload_documents(documents=[doc])

            st.session_state.doc_id = doc_id
            st.session_state.file_name = uploaded_file.name

            st.success("🎉 Your document is ready! Ask a question below.")


    question = st.text_input("Ask a question about your PDF")


    thinking_lines = [
        "🤔 DocBuddy is thinking...",
        "📚 Reading the document...",
        "🧠 Thinking hard...",
        "🔍 Searching the PDF...",
        "☕ Getting coffee while thinking..."
    ]


    if question:

        if not st.session_state.doc_id:

            st.warning("Please upload a PDF first.")

        else:

            with st.spinner(random.choice(thinking_lines)):

                results = client.search(
                    search_text=question,
                    filter=f"id eq '{st.session_state.doc_id}'",
                    top=3
                )

                results_list = list(results)


            contexts = []

            for result in results_list:

                content = result.get("content","")

                score = result.get("@search.score",0)

                if content and score > 0.3:
                    contexts.append(content[:1500])


            if not contexts:

                st.error("🤖 I couldn't find that in your PDF. Please ask something related to the document.")

            else:

                context_text = "\n\n".join(contexts)


                prompt = PromptTemplate(
                    input_variables=["context","question"],
                    template="""
You are DocBuddy.

Answer using only the context below.

If the answer is not in the document say:
"I couldn't find that in the uploaded PDF."

Context:
{context}

Question:
{question}

Answer:
"""
                )


                chain = prompt | llm


                try:

                    response = chain.invoke({
                        "context": context_text,
                        "question": question
                    })

                    answer = response.content if hasattr(response,"content") else str(response)


                    st.subheader("📄 DocBuddy Answer")

                    st.markdown(
                        f'<div class="result-box">{answer}</div>',
                        unsafe_allow_html=True
                    )

                except Exception:

                    st.warning("AI answer unavailable. Showing best matching text instead.")


                    st.markdown(
                        f'<div class="result-box">{context_text[:1200]}</div>',
                        unsafe_allow_html=True
                    )


    if st.button("⬅ Back to Home"):

        st.session_state.page = "home"
        st.session_state.doc_id = None
        st.session_state.file_name = None

        st.rerun()