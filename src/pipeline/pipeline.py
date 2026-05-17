# imports
import pandas as pd
from tqdm import tqdm

# classification step
def classification(df, classification_chain):
    results = []

    for i, row in tqdm(df.iterrows(), total=len(df), desc="Classifying Communications"):
        
        try:

            output = classification_chain.invoke(
                {'transcript' : row['transcript']}
            )
            
            results.append({
                "call_id" : row['call_id'],
                "predicted_call_type" : output.call_type,
                "confidence" : output.confidence
            })
        except Exception as e:
            
            print(f"Error classifiying transcript for call id {row['call_id']}, error {e}");
            
            results.append({
                "call_id" : row['call_id'],
                "predicted_call_type" : None,
                "confidence" : None
            })

    result_df = pd.DataFrame(results)
    df = df.merge(result_df, on = 'call_id')

    return df
    
# evaluation step

def run_evaluation(transcript, eval_plan, tone_chain, knowledge_chain, resolution_chain):
    results = {}
    
    if 'knowledge_accuracy' in eval_plan:
        try:
            result = knowledge_chain.invoke({"transcript":transcript})
            results['knowledge'] = result.model_dump()
        except Exception as e:
            results['knowledge'] = {"error" : str(e)}

    if 'tone_empathy' in eval_plan:
        try:
            result = tone_chain.invoke({"transcript":transcript})
            results['tone'] = result.model_dump()
        except Exception as e:
            results['tone'] = {"error" : str(e)}

    if 'resolution_quality' in eval_plan:
        try:
            result = resolution_chain.invoke({"transcript":transcript})
            results['resolution'] = result.model_dump()
        except Exception as e:
            results['resolution'] = {"error" : str(e)}

    return results

def apply_evaluation(df, tone_chain, knowledge_chain, resolution_chain):

    evaluation_outputs = []

    for i, row in tqdm(df.iterrows(), total=len(df), desc="Evaluating communications"):
        output = run_evaluation(
                                row['transcript'], 
                                row['evaluation_plan'],
                                tone_chain=tone_chain,
                                knowledge_chain=knowledge_chain,
                                resolution_chain=resolution_chain
        )

        evaluation_outputs.append({
            "call_id" : row['call_id'],
            "evaluation_output" : output
        })

    eval_df = pd.DataFrame(evaluation_outputs)
    df = df.merge(eval_df, on = 'call_id')
    return df

# final reporting step
def generate_final_output(evaluation_output, final_chain):
    
    try:
        output = final_chain.invoke({"evaluation_output":evaluation_output})

        return {
            "summary" : output.summary,
            "recommendations" : output.recommendations
        }
    except Exception as e:
        return {
            "summary" : None,
            "recommendations" : None,
            "error": str(e)
        }
    
def apply_final_report(df,final_chain):

    final_outputs = []

    for i, row in tqdm(df.iterrows(), total=len(df), desc="Creating final report"):
        output = generate_final_output(
                                    evaluation_output=row['evaluation_output'],
                                    final_chain=final_chain
        )
        
        final_outputs.append({
            "call_id":row['call_id'],
            "summary" : output.get("summary"),
            "recommendations" : output.get("recommendations")
        })

    final_df = pd.DataFrame(final_outputs)
    df = df.merge(final_df, on = 'call_id')
    return df