from tools import mock_searxng_search
import json


def decide_search(persona):

    persona = persona.lower()

    if "crypto" in persona:
        return "crypto"

    elif "finance" in persona:
        return "finance"

    else:
        return "ai"


def draft_post(bot_id, persona, context):

    post_text = (
        f"{persona[:60]} reacting to news: "
        f"{context[0]}"
    )

    output = {
        "bot_id": bot_id,
        "topic": "technology",
        "post_content": post_text[:280]
    }

    return output


def run_graph(bot_id, persona):

    print("\nPHASE 2 — LANGGRAPH")

    query = decide_search(persona)

    print("Search Query:", query)

    results = mock_searxng_search(query)

    print("Search Results:", results)

    output = draft_post(bot_id, persona, results)

    print("\nGenerated JSON:")

    print(json.dumps(output, indent=2))

    return output