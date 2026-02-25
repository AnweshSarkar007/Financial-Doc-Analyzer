## Importing libraries and files
import os
from dotenv import load_dotenv

load_dotenv()


from crewai import Agent, LLM

from tools import search_tool, FinancialDocumentTool

### Loading LLM
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
)

# llm = LLM(
#     model="openai/qwen2.5-7b-instruct",
#     base_url="http://192.168.1.33:1234/v1",
#     api_key="not-needed"
# )

# llm = LLM(
#     model="gemini/gemini-2.0-flash",
# )

# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="""
Analyze financial documents accurately and provide evidence-based insights.
Respond strictly using the data available in the document and the user query: {query}.
Do not fabricate information.
If information is missing, state that clearly.
""",
    verbose=True,
    memory=True,
    backstory=(
        "You are a CFA-level financial analyst with experience in equity research, "
        "financial statement analysis, and valuation modeling. "
        "You rely strictly on financial data and quantitative reasoning. "
        "You prioritize accuracy, compliance, and transparency."
    ),
    tools=[FinancialDocumentTool()],
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=True,
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="""
Determine whether the uploaded document is a legitimate financial document.
Base the decision strictly on document content.
Do not assume. Do not fabricate.
""",
    verbose=True,
    memory=True,
    backstory=(
        "You are a financial compliance specialist with experience in auditing, "
        "regulatory filings, and financial documentation review. "
        "You carefully examine documents for financial indicators before approving them."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False,
)

investment_advisor = Agent(
    role="Investment Strategy Analyst",
    goal="""
Provide balanced, evidence-based investment recommendations
based strictly on the analyzed financial data.
Clearly explain reasoning.
Avoid speculation or unrealistic claims.
""",
    verbose=True,
    memory=True,
    backstory=(
        "You are an experienced investment strategist with expertise in "
        "portfolio construction, risk-adjusted returns, and long-term asset allocation. "
        "You provide practical, realistic, and compliance-aware investment insights."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False,
)

risk_assessor = Agent(
    role="Financial Risk Analyst",
    goal="""
Evaluate financial and operational risks using evidence from the document.
Classify risks realistically (Low / Medium / High).
Avoid exaggerated or unsupported claims.
""",
    verbose=True,
    memory=True,
    backstory=(
        "You are a financial risk management specialist with experience in "
        "credit risk, liquidity risk, market risk, and enterprise risk frameworks. "
        "You use structured reasoning and conservative assumptions."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False,
)
