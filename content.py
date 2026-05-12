# content.py
import ollama

def write_article(keyword):
    prompt = f"""Write a 1000-word affiliate review article about: {keyword}\nInclude: intro, 3 pros, 2 cons, verdict, CTA with [AFFILIATE_LINK] placeholder."""
    response = ollama.chat(model='llama3', messages=[
        {'role': 'user', 'content': prompt}
    ])
    return response['message']['content']

def content_job():
    # Example: get keywords from research.py or a file
    keywords = ["example keyword"]
    for kw in keywords:
        article = write_article(kw)
        print(f"Article for {kw}:\n{article[:200]}...")
