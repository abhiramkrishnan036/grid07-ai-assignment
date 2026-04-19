from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Bot Personas
bot_personas = {
    "Bot_A": "I believe AI and crypto will solve all human problems. I am highly optimistic about technology, Elon Musk, and space exploration.",
    "Bot_B": "I believe tech monopolies are destroying society. I am highly critical of AI, social media, and billionaires.",
    "Bot_C": "I strictly care about markets, trading algorithms, and making money. I view everything through ROI."
}

# Convert personas to embeddings
persona_texts = list(bot_personas.values())
persona_embeddings = model.encode(persona_texts)

# Normalize vectors for cosine similarity
persona_embeddings = persona_embeddings / np.linalg.norm(
    persona_embeddings,
    axis=1,
    keepdims=True
)

dimension = persona_embeddings.shape[1]

# Use Inner Product index (for cosine similarity)
index = faiss.IndexFlatIP(dimension)

index.add(np.array(persona_embeddings))


def route_post_to_bots(post_content: str, threshold: float = 0.35):

    post_embedding = model.encode([post_content])

    # Normalize query vector
    post_embedding = post_embedding / np.linalg.norm(
        post_embedding,
        axis=1,
        keepdims=True
    )

    similarities, indices = index.search(
        np.array(post_embedding),
        k=3
    )

    matched_bots = []

    for i, similarity in zip(indices[0], similarities[0]):

        print("Similarity:", similarity)

        if similarity > threshold:
            bot_name = list(bot_personas.keys())[i]
            matched_bots.append(bot_name)

    return matched_bots