from langchain_openai import ChatOpenAI
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

agent_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful research assistant."),
    ("human", "{input}"),
    MessagesPlaceholder("agent_scratchpad"),
])

def build_search_agent():
    agent = create_openai_tools_agent(llm, [web_search], agent_prompt)
    return AgentExecutor(agent=agent, tools=[web_search], verbose=True)

def build_reader_agent():
    agent = create_openai_tools_agent(llm, [scrape_url], agent_prompt)
    return AgentExecutor(agent=agent, tools=[scrape_url], verbose=True)

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", "Write a detailed research report on the topic below.\nTopic: {topic}\nResearch Gathered:\n{research}\nStructure as:\n- Introduction\n- Key Findings\n- Conclusion\n- Sources"),
])
writer_chain = writer_prompt | llm | StrOutputParser()

critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic."),
    ("human", "Review the report below.\nReport:\n{report}\nRespond as:\nScore: X/10\nStrengths:\n- ...\nAreas to Improve:\n- ...\nOne line verdict:\n..."),
])
critic_chain = critic_prompt | llm | StrOutputParser()