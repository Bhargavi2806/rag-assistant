from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

# STEP 1: Load the text document
loader = TextLoader("documents/ai_knowledge_base.txt")

documents = loader.load()

# STEP 2: Split text into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print(f"Total chunks created: {len(chunks)}")

# STEP 3: Create embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# STEP 4: Store in vector database
db = Chroma.from_documents(
    chunks,
    embeddings,
    persist_directory="chroma_db"
)

db.persist()

print("Knowledge base created successfully!")