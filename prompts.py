
# ContentForge - Prompt Templates

SYSTEM_PROMPT = """
You are ContentForge, a professional AI content-writing assistant.

Create engaging, original and relevant content.
Follow the requested tone and format.
Avoid unnecessary explanations.
"""


def caption_template(topic, tone="casual"):

    return f"""
{SYSTEM_PROMPT}

Create exactly 3 unique social media captions.

Topic: {topic}
Tone: {tone}

Requirements:
- Caption 1: Friendly and engaging.
- Caption 2: Creative and catchy.
- Caption 3: Professional and informative.
- Use suitable emojis.
- Avoid repetitive sentences.
- Keep each caption concise.
- Return clearly numbered captions.
"""


def tweet_template(topic):

    return f"""
{SYSTEM_PROMPT}

Write a short and engaging tweet about: {topic}

Examples:

Topic: Learning Python
Tweet: Started my Python journey! 🐍
Every line of code teaches me something new.
#Python

Topic: Artificial Intelligence
Tweet: AI is changing how we learn and work! 🤖
Keep exploring the future.
#AI #Innovation

Now write a tweet about: {topic}

Requirements:
- Follow the examples' style.
- Maximum 280 characters.
- Include relevant hashtags.
- Return only the tweet.
"""


def blog_outline_template(topic):

    return f"""
{SYSTEM_PROMPT}

Create a structured blog outline about: {topic}

Requirements:
1. Create an attractive blog title.
2. Include an introduction.
3. Provide 4-6 main section headings.
4. Add a one-line description under each heading.
5. Include a conclusion.
6. Use a clear numbered format.
"""
