from html import parser

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

# tone evaluation
class ToneEvaluation(BaseModel):
    score : int = Field(description="Score between 1 to 5")
    reason : str = Field(description="Explanation for the score")

def tone_evaluation_chain(llm):

    parser = PydanticOutputParser(pydantic_object=ToneEvaluation)
    
    prompt = PromptTemplate(
        input_variables=['transcript'],
        partial_variables={'format_instructions' : parser.get_format_instructions()},
        template="""
        You are QA evaluator for customer support call

        Evaluate tone empathy of agent
        consider:
        1. was agent polite and professional ?
        2. Did agent show empathy ?
        3. Did agent aknowledge customer's issue?

        Transcript:
        {transcript}

        Format Instructions:
        {format_instructions}

        """
    )

    return prompt | llm | parser

# knowledge evaluation
class KnowledgeEvaluation(BaseModel):
    score : int = Field(description="Score between 1 to 5")
    reason : str = Field(description="Explanation for the score")

def knowledge_evaluation_chain(llm):

    parser = PydanticOutputParser(pydantic_object=KnowledgeEvaluation)
    
    prompt = PromptTemplate(
        input_variables=['transcript'],
        partial_variables={'format_instructions' : parser.get_format_instructions()},
        template="""
        You are QA evaluator for customer support call

        Evaluate tone knowledge accuracy of agent
        consider:
        1. Did agent provide correct and relevant information ?
        2. Was explanation clear and easy to understand ?
        3. Did agent avoid misleading statements ?

        Transcript:
        {transcript}

        Format Instructions:
        {format_instructions}

        """
    )

    return prompt | llm | parser

# resolution evaluation
class ResolutionEvaluation(BaseModel):
    score : int = Field(description="Score between 1 to 5")
    reason : str = Field(description="Explanation for the score")

def resolution_evaluation_chain(llm):

    parser = PydanticOutputParser(pydantic_object=ResolutionEvaluation)
    
    prompt = PromptTemplate(
        input_variables=['transcript'],
        partial_variables={'format_instructions' : parser.get_format_instructions()},
        template="""
        You are QA evaluator for customer support call

        Evaluate tone Resolution accuracy of agent
        consider:
        1. Did the agent fully resolve the customer's issue?
        2. Were next steps clearly communicated?
        3. Did the agent confirm resolution before ending?

        IMPORTANT:
        - if transcript does not contain enough information, give moderate score( 2 or 3 ) and explain why.

        Transcript:
        {transcript}

        Format Instructions:
        {format_instructions}

        """
    )

    return prompt | llm | parser
