from langchain_core.prompts import PromptTemplate

prompt=PromptTemplate(
    input_variables=["topic", "style"],
    template="Write a short fun fact about {topic} in the {style} style."
)

prompt_text=prompt.format(topic='AI', style='humorous')
print (prompt_text)