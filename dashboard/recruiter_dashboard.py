
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.pdf_parser import parse_pdf
from src.preprocessing import clean_text
from src.bert_ranker import semantic_scores
from src.ontology_matcher import load_skills,extract_skills
from src.xai_explainer import explain_fit
from src.clustering import cluster_resumes

st.title("Elite AI Resume Intelligence Platform")

job_desc = st.text_area("Paste Job Description")

uploaded = st.file_uploader("Upload Resume PDFs",type=["pdf"],accept_multiple_files=True)

if st.button("Analyze Candidates"):

    skills_db = load_skills()

    resumes=[]
    names=[]

    for file in uploaded:

        temp="temp.pdf"
        with open(temp,"wb") as f:
            f.write(file.getbuffer())

        txt=parse_pdf(temp)
        txt=clean_text(txt)

        resumes.append(txt)
        names.append(file.name)

    job=clean_text(job_desc)

    scores=semantic_scores(resumes,job)

    job_skills=extract_skills(job,skills_db)

    st.subheader("Candidate Ranking")

    ranking=[]

    for i,r in enumerate(resumes):

        rskills=extract_skills(r,skills_db)

        exp=explain_fit(rskills,job_skills)

        ranking.append((names[i],scores[i][0],exp))

    ranking=sorted(ranking,key=lambda x:x[1],reverse=True)

    for r in ranking:

        st.write("###",r[0])
        st.write("Similarity Score:",round(r[1],3))
        st.write("Matched Skills:",r[2]["matched_skills"][:10])
        st.write("Missing Skills:",r[2]["missing_skills"][:10])

    labels=cluster_resumes(resumes)

    st.subheader("Resume Clusters")

    for name,label in zip(names,labels):
        st.write(name,"Cluster:",label)
