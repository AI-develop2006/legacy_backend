from app.infrastructure.external.news_client import news_client

def sense_disruptions_node(state: dict):
    """LangGraph node to sense the environment."""
    print("\n[AGENT NODE]: Sensing global news for disruptions...")
    
    raw_articles = news_client.fetch_supply_chain_alerts()
    
    if not raw_articles:
        return {"disruptions": [], "status": "clear"}

    # We take the first major headline as our current 'crisis'
    top_news = raw_articles[0]
    
    return {
        "current_crisis": {
            "headline": top_news["title"],
            "description": top_news["description"],
            "source": top_news["source"]["name"]
        },
        "status": "alert"
    }