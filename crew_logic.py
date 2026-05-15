import os
from crewai import Agent, Task, Crew, Process, LLM

def run_content_crew(topic: str, provider: str, api_key: str):
    """
    Runs the CrewAI process to generate a blog post, LinkedIn post, and Twitter thread.
    Returns a dictionary with the results.
    """
    
    # Configure the LLM based on the selected provider
    if provider == "Gemini":
        os.environ["GEMINI_API_KEY"] = api_key
        os.environ["GOOGLE_API_KEY"] = api_key
        llm = LLM(
            model="gemini/gemini-2.5-flash",
            api_key=api_key,
            temperature=0.7
        )
    elif provider == "OpenAI":
        os.environ["OPENAI_API_KEY"] = api_key
        llm = LLM(
            model="gpt-4o",
            api_key=api_key,
            temperature=0.7
        )
    elif provider == "Anthropic":
        os.environ["ANTHROPIC_API_KEY"] = api_key
        llm = LLM(
            model="anthropic/claude-3-5-sonnet-latest",
            api_key=api_key,
            temperature=0.7
        )
    else:
        raise ValueError("Invalid provider selected.")

    # 1. Define Agents
    trend_researcher = Agent(
        role='Senior Content Researcher',
        goal=f'Research the latest trends, news, and key talking points about: {topic}',
        backstory='You are an expert researcher with a keen eye for finding engaging, accurate, and up-to-date information on any given topic. You know what audiences care about.',
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

    seo_writer = Agent(
        role='SEO Content Writer',
        goal='Write a highly engaging, SEO-optimized blog post based on the provided research.',
        backstory='You are a master wordsmith and SEO expert. You know how to structure articles with headings, bullet points, and engaging introductions to keep readers hooked.',
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

    social_media_specialist = Agent(
        role='Social Media Manager',
        goal='Create viral social media content (LinkedIn post and Twitter thread) based on the written blog post.',
        backstory='You are a social media guru who knows exactly how to format posts for maximum engagement on LinkedIn (professional, storytelling) and Twitter (punchy, thread format).',
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

    # 2. Define Tasks
    research_task = Task(
        description=f'Conduct comprehensive research on the topic: "{topic}". Gather at least 5 key insights, current trends, and interesting facts. Output a detailed research summary.',
        expected_output='A detailed markdown document containing 5 key insights, current trends, and interesting facts about the topic.',
        agent=trend_researcher
    )

    blog_task = Task(
        description='Using the research summary provided, write a comprehensive, engaging, and SEO-optimized blog post (approx 600-800 words). Include a catchy title, introduction, subheadings, and a conclusion.',
        expected_output='A complete, well-structured blog post in markdown format.',
        agent=seo_writer,
        context=[research_task]
    )

    linkedin_task = Task(
        description='Using the generated blog post, create a highly engaging LinkedIn post. It should start with a strong hook, tell a brief story or share key insights, use bullet points, and end with a call-to-action and relevant hashtags.',
        expected_output='A LinkedIn post formatted in markdown.',
        agent=social_media_specialist,
        context=[blog_task]
    )

    twitter_task = Task(
        description='Using the generated blog post, create a compelling Twitter thread (3-5 tweets). The first tweet must be a strong hook. Number each tweet (e.g., 1/5) and use relevant hashtags in the final tweet.',
        expected_output='A Twitter thread formatted in markdown.',
        agent=social_media_specialist,
        context=[blog_task]
    )

    # 3. Assemble the Crew
    crew = Crew(
        agents=[trend_researcher, seo_writer, social_media_specialist],
        tasks=[research_task, blog_task, linkedin_task, twitter_task],
        verbose=True,
        process=Process.sequential
    )

    # 4. Execute the Crew
    print(f"Starting Crew execution for topic: {topic}")
    crew.kickoff()
    
    # Retrieve outputs
    return {
        "blog": blog_task.output.raw,
        "linkedin": linkedin_task.output.raw,
        "twitter": twitter_task.output.raw,
        "research": research_task.output.raw
    }

if __name__ == "__main__":
    # For testing locally without Streamlit
    import sys
    from dotenv import load_dotenv
    load_dotenv()
    
    test_topic = "The Impact of Agentic AI on Software Engineering"
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Please set GEMINI_API_KEY environment variable.")
        sys.exit(1)
        
    results = run_content_crew(test_topic, api_key)
    print("=== BLOG ===")
    print(results["blog"])
    print("=== LINKEDIN ===")
    print(results["linkedin"])
    print("=== TWITTER ===")
    print(results["twitter"])
