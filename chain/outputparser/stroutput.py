from typing import Optional, List
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser,PydanticOutputParser
from pydantic import Field
from pydantic import BaseModel
load_dotenv()

model=ChatGroq(model="llama-3.3-70b-versatile")

jsonParser=JsonOutputParser()
# 1st Prompt
template1=PromptTemplate(template="I need a list of top 5 rich person with name, age, business, turnover. they should be belongs to country {country} {topic}.",
                         input_variables=["country"],
                        partial_variables={"topic": jsonParser.get_format_instructions()}
                         )

chain=template1 | model | jsonParser
#response=chain.invoke({"country":"India"})


class RichPerson(BaseModel):
    name: str = Field(description="the name of the rich person")
    age: int = Field(lt=200, description="the age of the rich person")
    business: Optional[str] = Field(description="the business of the rich person")
    turnover: str = Field(description="the turnover of the rich person")

# Wrapper model for LLM output
class RichPersonsOutput(BaseModel):
    richest_people: List[RichPerson] = Field(description="List of rich persons")

pydantic = PydanticOutputParser(pydantic_object=RichPersonsOutput)

chain2=template1 | model | pydantic

pyresult=chain2.invoke({"country":"India"})

print(pyresult) 
