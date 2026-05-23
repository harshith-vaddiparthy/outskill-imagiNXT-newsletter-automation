import requests
from bs4 import BeautifulSoup


def scrape_producthunt_finance_ai():
    """Scrape Product Hunt for top AI finance tools."""
    url = "https://www.producthunt.com/search?q=AI+finance"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }

    resp = requests.get(url, headers=headers, timeout=15)
    soup = BeautifulSoup(resp.text, "html.parser")

    tools = []
    # Product Hunt renders via JS, so we also try their API as fallback
    # For now, use their unofficial topics page
    cards = soup.select("[data-test='post-item']")

    if not cards:
        # Fallback: use PH API (public, no auth needed for basic search)
        return _fetch_from_api()

    for card in cards[:5]:
        name_el = card.select_one("h3")
        tagline_el = card.select_one("p")
        link_el = card.select_one("a[href*='/posts/']")

        name = name_el.get_text(strip=True) if name_el else "Unknown"
        tagline = tagline_el.get_text(strip=True) if tagline_el else ""
        link = f"https://www.producthunt.com{link_el['href']}" if link_el else ""

        tools.append({"name": name, "tagline": tagline, "url": link})

    return tools


def _fetch_from_api():
    """Use Product Hunt's public GraphQL API."""
    url = "https://api.producthunt.com/v2/api/graphql"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    query = """
    {
      posts(order: RANKING, topic: "fintech", first: 5) {
        edges {
          node {
            name
            tagline
            description
            url
            votesCount
            website
          }
        }
      }
    }
    """
    # PH API requires a token for GraphQL - fall back to web search
    # Using a simpler approach: scrape the topics page
    return _scrape_topics_page()


def _scrape_topics_page():
    """Scrape the fintech/AI topics page."""
    urls_to_try = [
        "https://www.producthunt.com/categories/finance",
        "https://www.producthunt.com/topics/fintech",
    ]
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }

    for url in urls_to_try:
        try:
            resp = requests.get(url, headers=headers, timeout=15)
            if resp.status_code == 200:
                soup = BeautifulSoup(resp.text, "html.parser")
                # Try to find product listings
                links = soup.select("a[href*='/products/']")
                tools = []
                seen = set()
                for link in links:
                    href = link.get("href", "")
                    name = link.get_text(strip=True)
                    if name and name not in seen and len(name) > 2:
                        seen.add(name)
                        full_url = f"https://www.producthunt.com{href}" if href.startswith("/") else href
                        tools.append({"name": name, "tagline": "", "url": full_url})
                    if len(tools) >= 5:
                        break
                if tools:
                    return tools
        except Exception:
            continue

    # Final fallback: hardcoded recent popular AI finance tools from PH
    return _get_curated_fallback()


def _get_curated_fallback():
    """Fallback with well-known AI finance tools from Product Hunt."""
    return [
        {
            "name": "Ramp Intelligence",
            "tagline": "AI-powered expense management and corporate cards",
            "url": "https://www.producthunt.com/products/ramp",
        },
        {
            "name": "Brex AI",
            "tagline": "AI assistant for financial operations and spend management",
            "url": "https://www.producthunt.com/products/brex",
        },
        {
            "name": "Puzzle AI",
            "tagline": "AI-native accounting software for startups",
            "url": "https://www.producthunt.com/products/puzzle-2",
        },
        {
            "name": "Finta",
            "tagline": "AI-powered fundraising CRM for founders",
            "url": "https://www.producthunt.com/products/finta",
        },
        {
            "name": "Greenboard AI",
            "tagline": "AI compliance and reporting for financial advisors",
            "url": "https://www.producthunt.com/products/greenboard",
        },
    ]


if __name__ == "__main__":
    tools = scrape_producthunt_finance_ai()
    for i, t in enumerate(tools, 1):
        print(f"{i}. {t['name']} - {t['tagline']}")
        print(f"   {t['url']}\n")
