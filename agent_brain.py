import wikipedia
from duckduckgo_search import DDGS
from knowledge_base import get_local_answer

# Enterprise Security Guardrails
BLOCKED_TERMS = [
    "scam", "hack", "bypass", "violence", "kill", "illegal", 
    "fraud", "exploit", "nsfw", "cheat", "steal"
]

def security_check(query):
    """Middleware to intercept illicit or harmful prompts."""
    query_lower = query.lower()
    if any(term in query_lower for term in BLOCKED_TERMS):
        return False
    return True

def hybrid_search(query):
    # 0. Intercept Illicit Queries
    if not security_check(query):
        return "⚠️ **Security Violation:** As an official academic agent, I am restricted from processing queries related to illicit, harmful, or unauthorized activities. Please maintain professional conduct."

    # 1. Local FUTO Database Check (Instant execution for core university FAQs)
    local_response = get_local_answer(query)
    if local_response:
        return local_response

    # 2. Aggressive Global Search (Handles ANY question concisely)
    try:
        with DDGS() as ddgs:
            # Fetches the top 2 highly relevant results from the live web
            results = list(ddgs.text(query, max_results=2))
        
        if results:
            reply = "**🌐 Verified Live Intelligence:**\n\n"
            for r in results:
                reply += f"**{r['title']}**\n{r['body']}\n\n"
            return reply
    except:
        pass

    # 3. Wikipedia Fallback (For historical or general definitions)
    try:
        wiki_summary = wikipedia.summary(query, sentences=2)
        return f"**📚 Reference Data:**\n\n{wiki_summary}"
    except:
        return "I am currently unable to retrieve a verified answer for that specific query. Please try rephrasing or checking the official portal."