
def explain_fit(resume_skills,job_skills):

    matched=list(set(resume_skills)&set(job_skills))
    missing=list(set(job_skills)-set(resume_skills))

    explanation={
        "matched_skills":matched,
        "missing_skills":missing,
        "fit_reason":f"{len(matched)} required skills matched"
    }

    return explanation
