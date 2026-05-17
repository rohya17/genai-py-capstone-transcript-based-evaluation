from src.utils.config_loader import load_config
from src.utils.llm_loader import load_llm
from src.utils.data_loader import load_transcripts
from src.utils.helpers import save_dataframe

from src.components.classification import get_classification_chain
from src.components.router import apply_routing
from src.components.evaluation import tone_evaluation_chain, knowledge_evaluation_chain, resolution_evaluation_chain
from src.components.reporting import get_final_report_chain

from src.pipeline.pipeline import classification, apply_evaluation, apply_final_report

def main():
    # load config
    config = load_config()

    # load llm 
    llm = load_llm(config=config)

    # load df
    df = load_transcripts()

    # get chains
    classification_chain = get_classification_chain(llm,config)
    tone_chain = tone_evaluation_chain(llm)
    knowledge_chain = knowledge_evaluation_chain(llm)
    resolution_chain = resolution_evaluation_chain(llm)
    final_chain = get_final_report_chain(llm)

    # run pipeline
    df = classification(df,classification_chain)
    df = apply_routing(df)
    df= apply_evaluation(df, tone_chain, knowledge_chain, resolution_chain)
    df = apply_final_report(df,final_chain)

    # save report
    save_dataframe(df=df,file_path="data/output.xlsx")
    print("Evaluation  report genrated and saved!!!")

if __name__ == "__main__":
    main()