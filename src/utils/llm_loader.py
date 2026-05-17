# import 
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
# from config_loader import load_config

def load_llm(config):
    
    load_dotenv()
    llm_provider = os.getenv('LLM_PROVIDER')
    
    if llm_provider == 'openai':
        llm = ChatOpenAI(
            model = config['llm']['openai_model'],
            temperature = config['llm']['temperature']
        )
    elif llm_provider == 'genai':
        llm = ChatGoogleGenerativeAI(
            model = config['llm']['genai_model'],
            temperature = config['llm']['temperature']
        )
    else:
        raise ValueError(f"Unsupported llm provider {llm_provider}")

    print(f"-> Loaded LLM for provider {llm_provider}")
    return llm

# test code
# laod_llm(load_config())