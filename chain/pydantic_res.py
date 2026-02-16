from langchain_groq import ChatGroq
from typing import TypedDict,Annotated,Optional,Literal
from pydantic import BaseModel, Field, ValidationError
from dotenv import load_dotenv
load_dotenv()

groqModel=ChatGroq(model_name="llama-3.3-70b-versatile")

class Schema(BaseModel):
    key_theme:list[str]=Field(description="must write down all the key themes mentioned in the review in a list")
    summarty:str=Field(description="must write a concise summary of the review")
    sentiment:Annotated[Literal['pos', 'neg'], Field(description="must determine the sentiment of the review as positive, negative or neutral")]
    happy_score:int=Field(lt=6,gt=0,description="must assign a happy score from 1 to 5 based on the review, where 5 is happiest and 1 is least happy", ge=1, le=5)
    pros:Optional[list[str]]=Field(default=None, description="must write down the pros mentioned in the review in a list, if there are no pros mentioned, return an empty list")
    cons:Optional[list[str]]=Field(default=None, description="must write down the cons mentioned in the review in a list, if there are no cons mentioned, return an empty list")
    name:Optional[str]=Field(default=None, description="must write down the name of the reviewer, if there is no name mentioned, return no-name")

structred_model=groqModel.with_structured_output(Schema,strict=True)

prompt="""
      The hardware is great, but the software is buggy and crashes frequently. The customer support is unresponsive and unhelpful. Overall, I am disappointed with this product.
      Hoping for the a software udpate to fix the issues. overall, it is an average phone with good feature but also some drawbacks.

        - Tarsem
        Summarize the review in one sentence, determine the sentiment (positive, negative, or neutral), and assign a happy score from 1 to 5 based on the review. 5 is happiest and 1 is least happy.
        """

response= structred_model.invoke(prompt)
sh= Schema.model_dump(response)
print (sh)