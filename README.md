# Resume-Application-Tracking-System-ATS-
A streamlined AI-powered ATS resume checker built with Streamlit and Gemini 2.5 Flash. Users upload a PDF resume and a job description to instantly get an ATS match score, missing keywords, strengths, weaknesses, and a professional HR-style evaluation using fast PDF-to-Base64 processing.
ATS Resume Checker — Powered by Gemini 2.5

An AI-driven ATS (Applicant Tracking System) resume evaluator built with Streamlit, Gemini 2.5 Flash, and PDF-to-Base64 encoding.
This app analyzes a user’s resume against any job description and returns:

A professional HR-style evaluation

ATS match percentage

Missing keywords

Strengths & weaknesses

Final thoughts for improvement

If you want to deploy a fast, reliable, and cost-efficient resume screener, this project is a good starting point.

🚀 Features

Upload PDF resumes (only PDFs allowed, intentionally strict)

Convert PDF → Base64 for Gemini ingestion

Two evaluation modes:

Resume Evaluation (HR Expert Mode)

ATS Match Score (ATS Algorithm Mode)

Uses Gemini 2.5 Flash for fast and cheap inference

Clean Streamlit UI

🛠️ Tech Stack

Python 3.9+

Streamlit

Google Gemini 2.5 Flash

Pillow (PIL)

dotenv

Base64 PDF conversion
