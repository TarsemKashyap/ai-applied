from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional
load_dotenv()

groqModel=ChatGroq(model_name="llama-3.3-70b-versatile")

class Review(TypedDict):
    key_theme:Annotated[str, "must write down all the key themes mentioned in the review in a list"]
    summarty:Annotated[str, "must write a concise summary of the review"]
    sentiment:Annotated[str, "must determine the sentiment of the review as positive, negative"]
    happy_score:Annotated[int, "must assign a happy score from 1 to 5 based on the review, where 5 is happiest and 1 is least happy"]
    pros:Annotated[Optional[list[str]], "must write down the pros mentioned in the review in a list, if there are no pros mentioned, return an empty list"]
    cons:Annotated[Optional[list[str]], "must write down the cons mentioned in the review in a list, if there are no cons mentioned, return an empty list"]

prompt="""
      The hardware is great, but the software is buggy and crashes frequently. The customer support is unresponsive and unhelpful. Overall, I am disappointed with this product.
      Hoping for the a software udpate to fix the issues. overall, it is an average phone with good feature but also some drawbacks.

        Summarize the review in one sentence, determine the sentiment (positive, negative, or neutral), and assign a happy score from 1 to 5 based on the review. 5 is happiest and 1 is least happy.
"""
stru_model=groqModel.with_structured_output(Review)
response=stru_model.invoke(prompt)
print(response)