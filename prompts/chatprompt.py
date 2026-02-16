## Roles
# system: The system role provides instructions to the AI model, guiding its behavior and responses. It sets the context for the conversation and can include specific guidelines or constraints for the model to follow.
# user: The user role represents the input from the person interacting with the AI model. It

from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate,HumanMessagePromptTemplate

chat_prompt=ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("You are a helpful assistant that provides fun facts about {subject}."),
    HumanMessagePromptTemplate.from_template("Tell me a fun fact about {subject}.")
])

prompt=chat_prompt.format_messages(subject="Quantum Computing")
print(prompt)