# publisher.py
import subprocess
import os

def publish_to_github(title, content, filename):
    post_path = os.path.join('posts', f'{filename}.md')
    with open(post_path, 'w', encoding='utf-8') as f:
        f.write(f'# {title}\n\n{content}')
    subprocess.run(['git', 'add', '.'])
    subprocess.run(['git', 'commit', '-m', f'New post: {title}'])
    subprocess.run(['git', 'push'])

def publish_job():
    # Example: publish a test post
    publish_to_github('Test Title', 'Test content', 'test-post')
