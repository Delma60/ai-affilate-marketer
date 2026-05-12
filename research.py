# research.py
from pytrends.request import TrendReq

def get_trending_keywords(niche):
    pytrends = TrendReq()
    pytrends.build_payload([niche], timeframe='now 7-d')
    related = pytrends.related_queries()
    return related[niche]['top']

def research_job():
    niche = "your niche here"
    keywords = get_trending_keywords(niche)
    # Save or return keywords as needed
    print(f"Top keywords for {niche}: {keywords}")
