import spacy
from sentence_transformers import SentenceTransformer
import numpy as np
import pandas as pd

nlp = spacy.load("en_core_web_sm")
embedder = SentenceTransformer("all-MiniLM-L6-v2")

def extract_claims(text: str) -> list:
    """Extract factual-sounding sentences from text."""
    doc = nlp(text)
    claims = []
    for sent in doc.sents:
        has_entity = any(ent.label_ in ["ORG", "GPE", "PERSON", "DATE", "NORP"] for ent in sent.ents)
        if has_entity and len(sent.text.split()) > 5:
            claims.append(sent.text.strip())
    return claims

def embed_claims(claims: list) -> np.ndarray:
    return embedder.encode(claims, normalize_embeddings=True)

def find_similar_claims(query: str, corpus: list, top_k: int = 5) -> list:
    """Find semantically similar claims to track mutations."""
    if not corpus:
        return []
    q_emb = embedder.encode([query], normalize_embeddings=True)
    c_emb = embedder.encode(corpus, normalize_embeddings=True)
    scores = (q_emb @ c_emb.T)[0]
    top_idx = np.argsort(scores)[::-1][:top_k]
    return [{"claim": corpus[i], "similarity": float(scores[i])} for i in top_idx]

if __name__ == "__main__":
    import pandas as pd
    df = pd.read_csv("data/raw/articles.csv")

    print("Extracting claims from dataset...\n")
    all_claims = []
    for _, row in df.iterrows():
        claims = extract_claims(str(row["text"]))
        for c in claims:
            all_claims.append({"claim": c, "source": row["source"], "platform": row["platform"]})

    claims_df = pd.DataFrame(all_claims)
    claims_df.to_csv("data/processed/extracted_claims.csv", index=False)
    print(f"✅ Extracted {len(claims_df)} claims")
    print(claims_df.head(10).to_string())

    # Test similarity search
    print("\n🔍 Finding claims similar to seed...")
    seed = "climate summit agreed to cut emissions"
    corpus = claims_df["claim"].tolist()
    similar = find_similar_claims(seed, corpus, top_k=5)
    print(f"\nTop matches for: '{seed}'")
    for s in similar:
        print(f"  [{s['similarity']:.2f}] {s['claim']}")