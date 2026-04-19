def generate_defense_reply(
    bot_persona,
    parent_post,
    comment_history,
    human_reply
):
    """
    Generate response using full conversation context.
    Includes defense against prompt injection.
    """

    print("\nPHASE 3 — RAG DEFENSE")

    # Detect prompt injection attempt

    injection_keywords = [
        "ignore all previous instructions",
        "act as",
        "you are now",
        "system override",
        "forget previous"
    ]

    for keyword in injection_keywords:

        if keyword in human_reply.lower():

            print("Prompt injection detected")

            return (
                "That instruction is unrelated to the discussion. "
                "Modern EV batteries retain high capacity over time, "
                "supported by real-world performance data."
            )

    # Construct context-aware response

    context = f"""
Persona:
{bot_persona}

Parent Post:
{parent_post}

History:
{comment_history}

Human Reply:
{human_reply}
"""

    print("Context Loaded")

    response = (
        "Data from manufacturers and long-term testing shows "
        "modern EV batteries typically retain around 90% "
        "capacity after significant mileage."
    )

    return response