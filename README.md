# AI Affiliate Marketer (Python Free Stack)

Automate your affiliate marketing workflow for free using Python and open-source tools. This project covers keyword research, AI content generation, publishing, analytics, and more — all without paid SaaS tools.

## Features
- **Research:** Finds trending keywords using Google Trends
- **Content:** Generates articles with local AI (Ollama + LLaMA 3)
- **Publishing:** Posts to GitHub Pages (free hosting)
- **Social/Email:** Ready for X/Twitter, Instagram, and email newsletter
- **Analytics:** Integrates with Google Search Console and pandas
- **Scheduler:** Runs everything automatically

## Project Structure
```
main.py               # Scheduler (runs all jobs)
research.py           # Finds trending keywords
content.py            # Generates articles with AI
publisher.py          # Publishes to blog/social
email_sender.py       # Sends newsletter
analytics.py          # Analyzes performance
optimizer.py          # Improves weak content
posts/                # Markdown articles
```

## Quickstart
1. Clone this repo and install dependencies:
   ```sh
   pip install -r req.txt
   ```
2. Install and run Ollama (https://ollama.com/)
3. Set up your GitHub Pages repo and configure git
4. Edit `main.py` to set your schedule and niche
5. Run the scheduler:
   ```sh
   python main.py
   ```

## Dependencies
See `req.txt` for required Python packages.

## Customization
- Edit each module to fit your niche, API keys, and workflow
- Add social/email integrations as needed

## License
MIT
