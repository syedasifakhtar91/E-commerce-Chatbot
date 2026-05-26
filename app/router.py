from semantic_router import Route
from semantic_router.routers import SemanticRouter
from semantic_router.encoders import HuggingFaceEncoder

encoder = HuggingFaceEncoder(
    name="sentence-transformers/all-MiniLM-L6-v2"
)

faq = Route(
    name="faq",
    utterances=[
        "return policy",
        "refund policy",
        "track order",
        "payment methods",
        "refund time",
        "What is your return policy?",
        "How can I track my order?",
        "How long does refund take?",
        "Can I return products?",
    ]
)

sql = Route(
    name="sql",
    utterances=[
        "nike shoes",
        "puma shoes",
        "formal shoes",
        "running shoes",
        "shoes under 3000",
        "discount shoes",
        "What is the price of puma running shoes?",
        "Are there any Puma shoes on sale?",
    ]
)

router = SemanticRouter(
    encoder=encoder,
    routes=[faq, sql],
    auto_sync="local",
    top_k=1
)

if __name__ == "__main__":
    print(router("return policy").name)
    print(router("nike shoes under 3000").name)