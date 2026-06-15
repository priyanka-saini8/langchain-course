import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()  # it will look for .env file, take all the env variables mentioned in .env file, and load there values in our env so that we can access them now


def main():
    print("Hello from langchain-course!")
    # print(os.environ.get("OPENAI_API_KEY"))

    information = '''
    Elon Reeve Musk ( EE-lon; born June 28, 1971) is a businessman and former public official known for his leadership of 
    Tesla and SpaceX. Musk has been the wealthiest person in the world since 2025; as of June 2026, Forbes estimates his net 
    worth to be US$835 billion.

    Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated in 1989 to Canada; he has Canadian citizenship 
    since his mother was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving 
    to California to pursue business ventures. In 1995, Musk co-founded the software company Zip2. Following its sale in 1999, 
    he co-founded X.com, an online payment company that later merged to form PayPal, which was acquired by eBay in 2002. Musk 
    also became an American citizen in 2002.
    '''

    summary_template = '''
    Given the information {information} about a person I want to create:
    1. A short summary
    2. Two interesting facts about them
    '''

    summary_prompt_template = PromptTemplate(input_variables=["information"], template=summary_template)
    llm = ChatOpenAI(temperature=0, model="gpt-5")
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})

if __name__ == "__main__":
    main()
