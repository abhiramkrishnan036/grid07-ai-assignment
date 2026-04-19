def mock_searxng_search(query: str):
    """
    Simulated search tool returning mock headlines
    """

    query = query.lower()

    if "crypto" in query:
        return [
            "Bitcoin hits new all-time high amid ETF approvals",
            "Ethereum network upgrade improves scalability"
        ]

    elif "ai" in query:
        return [
            "OpenAI releases new model impacting developers",
            "AI startups receive record investment funding"
        ]

    elif "finance" in query:
        return [
            "Federal Reserve signals interest rate changes",
            "Stock markets rally after strong earnings"
        ]

    else:
        return [
            "Technology sector continues steady growth",
            "Global markets remain stable"
        ]