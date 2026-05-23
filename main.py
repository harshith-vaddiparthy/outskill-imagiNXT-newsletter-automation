#!/usr/bin/env python3
"""Newsletter Automation - Scrapes Product Hunt for top AI finance tools and emails them."""

from scraper import scrape_producthunt_finance_ai
from template import generate_newsletter_html
from send_email import send_newsletter


def run():
    print("🔍 Scraping Product Hunt for AI finance tools...")
    tools = scrape_producthunt_finance_ai()
    print(f"✅ Found {len(tools)} tools")

    for i, t in enumerate(tools, 1):
        print(f"   {i}. {t['name']}")

    print("\n📧 Generating newsletter...")
    html = generate_newsletter_html(tools)

    print("📤 Sending email...")
    send_newsletter(html)
    print("🎉 Done!")


if __name__ == "__main__":
    run()
