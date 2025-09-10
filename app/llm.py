from dotenv import load_dotenv
import os
load_dotenv()
from langchain_community.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

OPENAI_KEY = os.getenv('OPENAI_API_KEY')
if not OPENAI_KEY:
    # We'll still allow the app to run in degraded mode without LLM
    OPENAI = None
else:
    OPENAI = OpenAI(openai_api_key=OPENAI_KEY, temperature=0.6)

def generate_resume_improvement(resume_dict):
    if not OPENAI:
        return "LLM not configured. Set OPENAI_API_KEY in environment."
    prompt = PromptTemplate(
        input_variables=["name","email","skills","experience"],
        template="""Improve this resume content. 
Name: {name}
Email: {email}
Skills: {skills}
Experience: {experience}

Provide a concise improved resume summary and suggest 3 bullet achievements."""
    )
    chain = LLMChain(llm=OPENAI, prompt=prompt)
    return chain.run(resume_dict)

def generate_interview_questions(role):
    if not OPENAI:
        return [f"Why do you want to work as a {role}?", f"Describe a challenging project you handled as a {role}."]
    prompt = PromptTemplate(
        input_variables=["role"],
        template="""Generate 5 concise technical and behavioral interview questions for the role: {role}."""
    )
    chain = LLMChain(llm=OPENAI, prompt=prompt)
    out = chain.run({"role": role})
    # split heuristically into lines
    return [q.strip() for q in out.split('\n') if q.strip()][:5]

def evaluate_answers(questions, answers):
    if not OPENAI:
        return {"note": "LLM not configured; no evaluation performed."}
    # Simple evaluation: give feedback for each answer
    results = []
    for q, a in zip(questions, answers):
        prompt = PromptTemplate(
            input_variables=["question","answer"],
            template="""You are a helpful interviewer. Provide a short feedback (1-2 sentences) on the answer.
Question: {question}
Answer: {answer}
Feedback:"""
        )
        chain = LLMChain(llm=OPENAI, prompt=prompt)
        fb = chain.run({"question": q, "answer": a.get("answer","")})
        results.append({"question": q, "answer": a.get("answer",""), "feedback": fb})
    return results
