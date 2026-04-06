import re
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

GROQ_API_KEY = "your_groq_api_key_here"

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile"
)

def parse_job_description(jd_text):
    prompt = PromptTemplate(
        input_variables=["jd_text"],
        template="""
        You are an expert recruiter. Analyze this job description:
        {jd_text}
        Extract and return in this exact format:
        JOB_TITLE: [title]
        REQUIRED_SKILLS: [comma separated must-have skills]
        PREFERRED_SKILLS: [comma separated nice-to-have skills]
        EXPERIENCE_REQUIRED: [years of experience needed]
        KEY_RESPONSIBILITIES: [top 3 responsibilities]
        """
    )
    chain = prompt | llm
    result = chain.invoke({"jd_text": jd_text})
    return result.content

def parse_cv(cv_text):
    prompt = PromptTemplate(
        input_variables=["cv_text"],
        template="""
        You are an expert HR assistant. Extract info from this CV:
        {cv_text}
        Extract and return in this exact format:
        NAME: [candidate name]
        EMAIL: [email address]
        SKILLS: [comma separated skills]
        EXPERIENCE_YEARS: [number of years]
        EDUCATION: [highest degree]
        PREVIOUS_ROLES: [previous job titles]
        SUMMARY: [2 line summary]
        """
    )
    chain = prompt | llm
    result = chain.invoke({"cv_text": cv_text})
    return result.content

def score_candidate(cv_parsed, jd_parsed):
    prompt = PromptTemplate(
        input_variables=["cv_data", "jd_data"],
        template="""
        You are a senior recruiter. Compare candidate to job.
        JOB REQUIREMENTS: {jd_data}
        CANDIDATE PROFILE: {cv_data}
        Return in this exact format:
        MATCH_SCORE: [score out of 100]
        MATCHING_SKILLS: [matching skills]
        MISSING_SKILLS: [missing skills]
        EXPERIENCE_FIT: [Good/Average/Poor]
        RECOMMENDATION: [Shortlist/Maybe/Reject]
        REASON: [2-3 lines]
        """
    )
    chain = prompt | llm
    result = chain.invoke({"cv_data": cv_parsed, "jd_data": jd_parsed})
    return result.content

def generate_email(candidate_name, job_title, recommendation, reason):
    prompt = PromptTemplate(
        input_variables=["name", "job", "recommendation", "reason"],
        template="""
        Write a professional HR email:
        Candidate: {name}
        Job: {job}
        Decision: {recommendation}
        Reason: {reason}
        Shortlist = invite for interview
        Maybe = ask for more info
        Reject = politely decline
        Sign off as: HireIQ Recruitment Team
        """
    )
    chain = prompt | llm
    result = chain.invoke({
        "name": candidate_name,
        "job": job_title,
        "recommendation": recommendation,
        "reason": reason
    })
    return result.content

def extract_score(text):
    patterns = [
        r"MATCH_SCORE:\s*(\d+)",
        r"(\d+)\s*/\s*100",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            score = int(match.group(1))
            if 0 <= score <= 100:
                return score
    return 0

def extract_recommendation(text):
    match = re.search(r"RECOMMENDATION:\s*(\w+)", text, re.IGNORECASE)
    if match:
        rec = match.group(1).strip().lower()
        if rec in ["shortlist", "shortlisted", "yes", "hire"]:
            return "Shortlist"
        elif rec in ["reject", "rejected", "no"]:
            return "Reject"
    return "Maybe"

def extract_reason(text):
    match = re.search(r"REASON:\s*(.+?)(?=\n[A-Z_]+:|$)", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return "No reason provided"
