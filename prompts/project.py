from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate,HumanMessagePromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv  
load_dotenv()

chat_model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
print("Blog post generator")
print("provide ideas of topic for blog posts-")

topic=input("Enter blog post topic: ")
chat_prompt_template=ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("You are a professional blog writer. Help me generate informative, engaging content for a blog post about {topic}."),
    HumanMessagePromptTemplate.from_template("Write a blog post about {topic}.")
])

chat_history=[]
while True:
    user_input=input("Enter your input (or 'exit' to quit): ")
    if user_input.lower() == 'exit':
        break
    messages=chat_prompt_template.format_messages(topic=user_input)

    for prev in chat_history:
        messages.append(prev)
    
    messages.append(HumanMessagePromptTemplate.from_template(user_input).format_messages(user_input=user_input)[0])
    response=chat_model.invoke(messages)
    print("AI Response:", response.content)
