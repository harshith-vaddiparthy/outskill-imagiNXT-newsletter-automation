from datetime import date


def generate_newsletter_html(tools):
    """Generate a beautiful HTML newsletter with the top 5 AI finance tools."""
    today = date.today().strftime("%B %d, %Y")

    tool_cards = ""
    for i, tool in enumerate(tools, 1):
        tool_cards += f"""
        <tr>
          <td style="padding: 20px 30px;">
            <table width="100%" cellpadding="0" cellspacing="0" style="background: #ffffff; border-radius: 12px; border: 1px solid #e8e8e8; overflow: hidden;">
              <tr>
                <td style="padding: 24px 28px;">
                  <table width="100%" cellpadding="0" cellspacing="0">
                    <tr>
                      <td>
                        <span style="display: inline-block; background: #ff6154; color: white; font-size: 12px; font-weight: 700; padding: 4px 10px; border-radius: 20px; letter-spacing: 0.5px;">#{i}</span>
                      </td>
                    </tr>
                    <tr>
                      <td style="padding-top: 12px;">
                        <a href="{tool['url']}" style="color: #1a1a1a; text-decoration: none; font-size: 20px; font-weight: 700; font-family: 'Georgia', serif;">{tool['name']}</a>
                      </td>
                    </tr>
                    <tr>
                      <td style="padding-top: 8px;">
                        <p style="margin: 0; color: #555555; font-size: 15px; line-height: 1.5;">{tool['tagline']}</p>
                      </td>
                    </tr>
                    <tr>
                      <td style="padding-top: 16px;">
                        <a href="{tool['url']}" style="display: inline-block; background: #ff6154; color: white; text-decoration: none; padding: 10px 20px; border-radius: 8px; font-size: 13px; font-weight: 600;">View on Product Hunt &rarr;</a>
                      </td>
                    </tr>
                  </table>
                </td>
              </tr>
            </table>
          </td>
        </tr>"""

    html = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="margin: 0; padding: 0; background-color: #f4f1eb; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background-color: #f4f1eb; padding: 40px 20px;">
    <tr>
      <td align="center">
        <table width="600" cellpadding="0" cellspacing="0" style="max-width: 600px; width: 100%;">
          <!-- Header -->
          <tr>
            <td style="background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 40px 30px; border-radius: 16px 16px 0 0; text-align: center;">
              <h1 style="margin: 0; color: #ffffff; font-size: 28px; font-weight: 800; letter-spacing: -0.5px;">&#9889; AI Finance Tools</h1>
              <p style="margin: 8px 0 0; color: #a0aec0; font-size: 14px;">Top 5 picks from Product Hunt &bull; {today}</p>
            </td>
          </tr>

          <!-- Intro -->
          <tr>
            <td style="background: #fafafa; padding: 24px 30px 8px;">
              <p style="margin: 0; color: #333; font-size: 15px; line-height: 1.6;">Here are today's top AI-powered finance tools making waves on Product Hunt. From expense management to compliance — the future of finance is here.</p>
            </td>
          </tr>

          <!-- Tool Cards -->
          {tool_cards}

          <!-- Footer -->
          <tr>
            <td style="padding: 30px; text-align: center; border-top: 1px solid #e8e8e8;">
              <p style="margin: 0; color: #999; font-size: 12px;">Curated daily from Product Hunt &bull; Built with &#10084;&#65039;</p>
              <p style="margin: 8px 0 0; color: #bbb; font-size: 11px;">Reply to this email to unsubscribe</p>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>"""
    return html
