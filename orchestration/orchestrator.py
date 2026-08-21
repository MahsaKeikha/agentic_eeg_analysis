ORDER=["data_quality","preprocessing","artifact_review","feature_analysis","interpretation_support","human_review"]
def orchestrate(context): return {"workflow":ORDER,"context":context,"status":"review_required"}
