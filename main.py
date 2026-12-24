import time  # Measure response time
import numpy as np  # Perform vector calculations
from openai import OpenAI   # Generate embeddings and LLM answers
from dotenv import load_dotenv   # Load the API key from .env
import json  # Read JSON contract data
import sqlite3  # Store and query structured contract data
import re   # Use regular expressions for text cleaning

# Load contract data from the JSON file
with open("data/contracts.json", "r") as file:
    contracts = json.load(file)

# Inspect the dataset structure and sample record
print(type(contracts))
print(type(contracts[0]))
print(len(contracts))
print(contracts[0])


# Standardize company names
def clean_company_name(name):
    # Handle missing company names
    if name is None:
        return "unknown"

    # Remove extra whitespace and convert to lowercase
    return name.strip().lower()


# Convert contract amounts to integers
def clean_amount(amount):
    # Preserve missing contract amounts
    if amount is None:
        return None

    # Convert the input to a string
    amount = str(amount)

    # Remove dollar signs and commas
    amount = amount.replace("$", "").replace(",", "")

    # Convert the cleaned string to an integer
    return int(amount)


# Test company name cleaning
print(clean_company_name(" TechNova "))
print(clean_company_name("TECHNOVA"))

# Test contract amount cleaning
print(clean_amount("$5,000,000"))
print(clean_amount("3200000"))
print(clean_amount(2100000))

# Clean all contract records
for contract in contracts:
    contract["company"] = clean_company_name(contract["company"])
    contract["amount"] = clean_amount(contract["amount"])

# Display cleaned contract records
print(contracts)

# Connect to the SQLite database
conn = sqlite3.connect("contracts.db")
cursor = conn.cursor()

# Create the contracts table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS contracts (
        contract_id TEXT PRIMARY KEY,
        company TEXT,
        client TEXT,
        amount INTEGER,
        date TEXT,
        description TEXT
    )
""")

conn.commit()   # It saves pending transaction changes to the database

# Insert cleaned contracts into the database
for contract in contracts:             # The loop takes each Python dictionary and inserts its values into the SQLite table
    cursor.execute("""
        INSERT OR REPLACE INTO contracts
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        contract["contract_id"],
        contract["company"],
        contract["client"],
        contract["amount"],
        contract["date"],
        contract["description"]
    ))

conn.commit()

# Retrieve all contract records
cursor.execute("SELECT * FROM contracts")

for row in cursor.fetchall():   # fetchall() retrieve all remaining rows
    print(row)

# Close the database connection
conn.close()

# Preprocess contract descriptions
def preprocess_text(text):
    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^\w\s]", "", text)

    # Split text into individual words
    tokens = text.split()

    return tokens


# Test text preprocessing
print(preprocess_text(contracts[0]["description"]))

# Load the API key from the .env file
load_dotenv()

# Initialize the OpenAI client
client = OpenAI()


# Convert text into a numerical embedding
def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )

    return response.data[0].embedding

# Generate and store contract embeddings in memory
for contract in contracts:
    contract["embedding"] = get_embedding(contract["description"])

# Retrieve the stored embedding for the first contract
embedding = contracts[0]["embedding"]

# Inspect the embedding
print(embedding[:5])
print("Embedding dimensions:", len(embedding))

# Calculate similarity between two embeddings
def cosine_similarity(a, b):   # Cosine similarity measures the similarity between two vectors based on their direction rather than their magnitude
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# Generate a query embedding and retrieve a contract embedding
query = "cloud computing"
query_embedding = get_embedding(query)

contract_embedding = contracts[1]["embedding"]

# Calculate semantic similarity
score = cosine_similarity(query_embedding, contract_embedding)

print("Query:", query)
print("Description:", contracts[1]["description"])
print("Similarity:", score)

## Find the most relevant contracts
def semantic_search(contracts, query, top_k=2):
    results = []

    # Generate an embedding for the query
    query_embedding = get_embedding(query)

    for contract in contracts:
        # Reuse the existing contract embedding
        contract_embedding = contract["embedding"]

        # Calculate similarity
        score = cosine_similarity(query_embedding, contract_embedding)

        results.append((contract, score))

    # Sort and return the most relevant contracts
    results = sorted(results, key=lambda x: x[1], reverse=True)

    return results[:top_k]

# Test semantic search
results = semantic_search(contracts, "cloud computing")

for contract, score in results:
    print(contract["description"], round(score, 4))

# Answer questions using retrieved contract information
def answer_question(contracts, question):

    # Retrieve the most relevant contracts
    results = semantic_search(contracts, question, top_k=2)

    # Prepare contract context without embedding vectors
    # The LLM needs the original contract information, not numerical vectors.
    # Excluding embeddings reduces input token usage, cost, and potentially latency.
    # Embeddings have already served their purpose during retrieval.
    context = "\n".join(
        str({k: v for k, v in contract.items() if k != "embedding"})
        for contract, score in results
    )

     # Generate an answer using the retrieved context
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Answer using only the provided contract data. "
                           "If the information is unavailable, say so."
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {question}"
            }
        ]
    )

    return response.choices[0].message.content


# Test RAG and measure response time
question = "Which company provides cloud migration services?"

start = time.perf_counter()

answer = answer_question(contracts, question)

elapsed_time = time.perf_counter() - start

print("Question:", question)
print("Answer:", answer)
print("Response time:", round(elapsed_time, 2), "seconds")
