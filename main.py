# AppIntel AI - Application Dataset Generator

import pandas as pd
from pathlib import Path

apps = [
    # CRM and Sales
    (1, "Salesforce", "CRM and Sales", "https://salesforce.com", "https://developer.salesforce.com"),
    (2, "HubSpot", "CRM and Sales", "https://hubspot.com", "https://developers.hubspot.com"),
    (3, "Pipedrive", "CRM and Sales", "https://pipedrive.com", "https://developers.pipedrive.com"),
    (4, "Attio", "CRM and Sales", "https://attio.com", "https://docs.attio.com"),
    (5, "Twenty", "CRM and Sales", "https://twenty.com", "https://docs.twenty.com"),
    (6, "Podio", "CRM and Sales", "https://podio.com", "https://developers.podio.com"),
    (7, "Zoho CRM", "CRM and Sales", "https://zoho.com/crm", "https://www.zoho.com/crm/developer/docs/"),
    (8, "Close", "CRM and Sales", "https://close.com", "https://developer.close.com"),
    (9, "Copper", "CRM and Sales", "https://copper.com", "https://developer.copper.com"),
    (10, "DealCloud", "CRM and Sales", "https://dealcloud.com", "https://api.docs.dealcloud.com"),

    # Support and Helpdesk
    (11, "Zendesk", "Support and Helpdesk", "https://zendesk.com", "https://developer.zendesk.com"),
    (12, "Intercom", "Support and Helpdesk", "https://intercom.com", "https://developers.intercom.com"),
    (13, "Freshdesk", "Support and Helpdesk", "https://freshdesk.com", "https://developers.freshdesk.com"),
    (14, "Front", "Support and Helpdesk", "https://front.com", "https://dev.frontapp.com"),
    (15, "Pylon", "Support and Helpdesk", "https://usepylon.com", "https://docs.usepylon.com"),
    (16, "LiveAgent", "Support and Helpdesk", "https://liveagent.com", "https://www.liveagent.com/api/"),
    (17, "Plain", "Support and Helpdesk", "https://plain.com", "https://www.plain.com/docs"),
    (18, "Help Scout", "Support and Helpdesk", "https://helpscout.com", "https://developer.helpscout.com"),
    (19, "Gorgias", "Support and Helpdesk", "https://gorgias.com", "https://developers.gorgias.com"),
    (20, "Gladly", "Support and Helpdesk", "https://gladly.com", "https://developer.gladly.com"),

    # Communications and Messaging
    (21, "Slack", "Communications and Messaging", "https://slack.com", "https://api.slack.com"),
    (22, "Twilio", "Communications and Messaging", "https://twilio.com", "https://www.twilio.com/docs"),
    (23, "Zoho Cliq", "Communications and Messaging", "https://zoho.com/cliq", "https://www.zoho.com/cliq/help/restapi/"),
    (24, "Lark", "Communications and Messaging", "https://larksuite.com", "https://open.larksuite.com"),
    (25, "Pumble", "Communications and Messaging", "https://pumble.com", "https://pumble.com/api"),
    (26, "Discord", "Communications and Messaging", "https://discord.com", "https://discord.com/developers/docs"),
    (27, "Telegram", "Communications and Messaging", "https://telegram.org", "https://core.telegram.org"),
    (28, "WhatsApp Business", "Communications and Messaging", "https://business.whatsapp.com", "https://developers.facebook.com/docs/whatsapp"),
    (29, "Aircall", "Communications and Messaging", "https://aircall.io", "https://developer.aircall.io"),
    (30, "Vonage", "Communications and Messaging", "https://vonage.com", "https://developer.vonage.com"),

    # Marketing, Ads, Email and Social
    (31, "Google Ads", "Marketing and Advertising", "https://ads.google.com", "https://developers.google.com/google-ads"),
    (32, "Meta Ads", "Marketing and Advertising", "https://facebook.com/business", "https://developers.facebook.com/docs/marketing-apis"),
    (33, "LinkedIn Ads", "Marketing and Advertising", "https://linkedin.com", "https://learn.microsoft.com/linkedin/marketing"),
    (34, "GoHighLevel", "Marketing and Advertising", "https://gohighlevel.com", "https://highlevel.stoplight.io"),
    (35, "Mailchimp", "Marketing and Advertising", "https://mailchimp.com", "https://mailchimp.com/developer"),
    (36, "Klaviyo", "Marketing and Advertising", "https://klaviyo.com", "https://developers.klaviyo.com"),
    (37, "systeme.io", "Marketing and Advertising", "https://systeme.io", "https://systeme.io"),
    (38, "Pinterest", "Marketing and Advertising", "https://pinterest.com", "https://developers.pinterest.com"),
    (39, "Threads", "Marketing and Advertising", "https://threads.net", "https://developers.facebook.com/docs/threads"),
    (40, "SendGrid", "Marketing and Advertising", "https://sendgrid.com", "https://www.twilio.com/docs/sendgrid"),

    # Ecommerce
    (41, "Shopify", "Ecommerce", "https://shopify.com", "https://shopify.dev"),
    (42, "WooCommerce", "Ecommerce", "https://woocommerce.com", "https://woocommerce.com/document/woocommerce-rest-api"),
    (43, "BigCommerce", "Ecommerce", "https://bigcommerce.com", "https://developer.bigcommerce.com"),
    (44, "Salesforce Commerce Cloud", "Ecommerce", "https://salesforce.com", "https://developer.salesforce.com/docs/commerce"),
    (45, "Magento", "Ecommerce", "https://business.adobe.com/products/magento/magento-commerce.html", "https://developer.adobe.com/commerce"),
    (46, "Squarespace", "Ecommerce", "https://squarespace.com", "https://developers.squarespace.com"),
    (47, "Ecwid", "Ecommerce", "https://ecwid.com", "https://api-docs.ecwid.com"),
    (48, "Gumroad", "Ecommerce", "https://gumroad.com", "https://gumroad.com/api"),
    (49, "Amazon Selling Partner", "Ecommerce", "https://sell.amazon.com", "https://developer-docs.amazon.com/sp-api"),
    (50, "Fanbasis", "Ecommerce", "https://fanbasis.com", "https://fanbasis.com"),

    # Data, SEO and Scraping
    (51, "DataForSEO", "Data and SEO", "https://dataforseo.com", "https://docs.dataforseo.com"),
    (52, "SE Ranking", "Data and SEO", "https://seranking.com", "https://seranking.com/api"),
    (53, "Ahrefs", "Data and SEO", "https://ahrefs.com", "https://ahrefs.com/api"),
    (54, "MrScraper", "Data and SEO", "https://mrscraper.com", "https://docs.mrscraper.com"),
    (55, "Apify", "Data and SEO", "https://apify.com", "https://docs.apify.com"),
    (56, "Firecrawl", "Data and SEO", "https://firecrawl.dev", "https://docs.firecrawl.dev"),
    (57, "Bright Data", "Data and SEO", "https://brightdata.com", "https://docs.brightdata.com"),
    (58, "Sherlock", "Data and SEO", "https://github.com/sherlock-project/sherlock", "https://github.com/sherlock-project/sherlock"),
    (59, "Waterfall.io", "Data and SEO", "https://waterfall.io", "https://waterfall.io"),
    (60, "Clay", "Data and SEO", "https://clay.com", "https://university.clay.com"),

    # Developer, Infra and Data Platforms
    (61, "GitHub", "Developer and Infrastructure", "https://github.com", "https://docs.github.com/rest"),
    (62, "Vercel", "Developer and Infrastructure", "https://vercel.com", "https://vercel.com/docs/rest-api"),
    (63, "Netlify", "Developer and Infrastructure", "https://netlify.com", "https://docs.netlify.com/api"),
    (64, "Cloudflare", "Developer and Infrastructure", "https://cloudflare.com", "https://developers.cloudflare.com/api"),
    (65, "Supabase", "Developer and Infrastructure", "https://supabase.com", "https://supabase.com/docs"),
    (66, "Neo4j", "Developer and Infrastructure", "https://neo4j.com", "https://neo4j.com/docs/api"),
    (67, "Snowflake", "Developer and Infrastructure", "https://snowflake.com", "https://docs.snowflake.com"),
    (68, "MongoDB Atlas", "Developer and Infrastructure", "https://mongodb.com", "https://www.mongodb.com/docs/atlas/api"),
    (69, "Datadog", "Developer and Infrastructure", "https://datadoghq.com", "https://docs.datadoghq.com/api"),
    (70, "Sentry", "Developer and Infrastructure", "https://sentry.io", "https://docs.sentry.io/api"),

    # Productivity and Project Management
    (71, "Notion", "Productivity", "https://notion.so", "https://developers.notion.com"),
    (72, "Airtable", "Productivity", "https://airtable.com", "https://airtable.com/developers"),
    (73, "Linear", "Productivity", "https://linear.app", "https://developers.linear.app"),
    (74, "Jira", "Productivity", "https://atlassian.com/software/jira", "https://developer.atlassian.com"),
    (75, "Asana", "Productivity", "https://asana.com", "https://developers.asana.com"),
    (76, "Monday.com", "Productivity", "https://monday.com", "https://developer.monday.com"),
    (77, "ClickUp", "Productivity", "https://clickup.com", "https://clickup.com/api"),
    (78, "Coda", "Productivity", "https://coda.io", "https://coda.io/developers"),
    (79, "Smartsheet", "Productivity", "https://smartsheet.com", "https://smartsheet.com/developers"),
    (80, "Harvest", "Productivity", "https://getharvest.com", "https://help.getharvest.com/api-v2"),

    # Finance and Fintech
    (81, "Stripe", "Finance and Fintech", "https://stripe.com", "https://docs.stripe.com/api"),
    (82, "Plaid", "Finance and Fintech", "https://plaid.com", "https://plaid.com/docs"),
    (83, "Binance", "Finance and Fintech", "https://binance.com", "https://developers.binance.com"),
    (84, "Paygent Connect", "Finance and Fintech", "https://www.paygent.co.jp", "https://www.nmi.com"),
    (85, "iPayX", "Finance and Fintech", "https://ipayx.ai", "https://ipayx.ai/docs"),
    (86, "QuickBooks", "Finance and Fintech", "https://quickbooks.intuit.com", "https://developer.intuit.com"),
    (87, "Xero", "Finance and Fintech", "https://xero.com", "https://developer.xero.com"),
    (88, "Brex", "Finance and Fintech", "https://brex.com", "https://developer.brex.com"),
    (89, "Ramp", "Finance and Fintech", "https://ramp.com", "https://docs.ramp.com"),
    (90, "PitchBook", "Finance and Fintech", "https://pitchbook.com", "https://pitchbook.com"),

    # AI, Research and Media
    (91, "NotebookLM", "AI and Media", "https://notebooklm.google", "https://cloud.google.com/gemini"),
    (92, "Otter AI", "AI and Media", "https://otter.ai", "https://help.otter.ai"),
    (93, "Fathom", "AI and Media", "https://fathom.video", "https://fathom.video"),
    (94, "Consensus", "AI and Media", "https://consensus.app", "https://consensus.app"),
    (95, "Reducto", "AI and Media", "https://reducto.ai", "https://docs.reducto.ai"),
    (96, "Devin", "AI and Media", "https://devin.ai", "https://docs.devin.ai"),
    (97, "Higgsfield", "AI and Media", "https://higgsfield.ai", "https://higgsfield.ai/cli"),
    (98, "Mermaid CLI", "AI and Media", "https://github.com/mermaid-js/mermaid-cli", "https://github.com/mermaid-js/mermaid-cli"),
    (99, "YouTube Transcript", "AI and Media", "https://transcriptapi.com", "https://transcriptapi.com"),
    (100, "Grain", "AI and Media", "https://grain.com", "https://grain.com"),
]

columns = [
    "id",
    "app_name",
    "category",
    "website",
    "documentation_url"
]

df = pd.DataFrame(apps, columns=columns)

output_path = Path("data/apps.csv")
df.to_csv(output_path, index=False)

print("AppIntel AI - Dataset Generator")
print("-" * 40)
print(f"Total applications: {len(df)}")
print(f"Categories: {df['category'].nunique()}")
print(f"Dataset saved to: {output_path.resolve()}")
print("\nApplications per category:")
print(df["category"].value_counts())