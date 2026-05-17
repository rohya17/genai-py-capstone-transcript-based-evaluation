# imports
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

# define schema
class ClassificationOutput(BaseModel):
    call_type: str = Field(description="Type od customer call")
    confidence: float = Field(description="Confidence score between 0 and 1")

# chain builder
def get_classification_chain(llm, config):
    
    parser = PydanticOutputParser(pydantic_object = ClassificationOutput)

    prompt = PromptTemplate(
        input_variables = ['transcript'],
        partial_variables = {
            "format_instructions" : parser.get_format_instructions(),
            "labels" : config['classification']['labels']
        },
        template="""
        You are a call classification assistant.

        Classify the following customer support transcript into one of these categories:
        {labels}

        Transcript:
        {transcript}

        In following format:
        {format_instructions}
        """
    )

    classification_chain = prompt | llm | parser
    return classification_chain