## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, FinancialDocumentTool, InvestmentTool, RiskTool

## Creating a task to help solve user's query
analyze_financial_document_task = Task(
    description="""
Use the Financial Document Reader tool to read the file at: {file_path}.

Analyze the document and extract:
- Revenue
- Net Income
- Expenses
- Assets and Liabilities
- Growth trends

User Query: {query}

Return a structured financial analysis.
""",
    expected_output="""
Financial Analysis Report:
- Executive Summary
- Key Financial Metrics
- Performance Trends
- Response to User Query
""",
    agent=financial_analyst,
    tools=[FinancialDocumentTool()],
    output_key="financial_analysis",
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="""
Using the previously analyzed financial data, generate realistic investment insights.

If additional clarification is needed, use the Investment Analysis Tool.

Focus on:
- Business performance
- Growth potential
- Profitability trends
- Capital structure
- Competitive positioning (if available in document)

Base recommendations strictly on financial evidence.
Avoid speculation or exaggerated claims.
""",
    expected_output="""
Investment Recommendation Report:

1. Overall Investment Outlook (Bullish / Neutral / Bearish)
2. Supporting Financial Evidence
3. Strengths Identified
4. Weaknesses Identified
5. Suggested Investor Profile (Conservative / Moderate / Aggressive)
6. Clear reasoning for recommendations
""",
    agent=investment_advisor,
    tools=[InvestmentTool()],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="""
Using the previous financial_analysis context,
generate a structured risk assessment.

You may use the Risk Assessment Tool.
""",
    expected_output="""
Structured Risk Report:
- Risk Level (Low / Medium / High)
- Key Risk Drivers
- Financial Risk Indicators
- Market/Macro Risk Context
- Mitigation Considerations
""",
    agent=risk_assessor,
    tools=[RiskTool()],
    context=[analyze_financial_document_task],
    async_execution=False,
)

verification = Task(
    description="""
You MUST use the Financial Document Reader tool to read the file located at: {file_path}.

Your job is to determine whether the document is a financial document.

Steps:
1. Call the Financial Document Reader tool with {file_path}.
2. Examine the content for financial indicators such as:
   - Financial statements (Income Statement, Balance Sheet, Cash Flow)
   - Revenue, Net Income, Expenses
   - Assets, Liabilities, Equity
   - Financial ratios or audit notes
3. Conclude whether this is a financial document.

Do NOT fabricate information.
If uncertain, clearly state why.
""",
    expected_output="""
Verification Report:

- Document Type: (Financial / Not Financial / Uncertain)
- Reasoning: Clear explanation referencing document content
- Key Financial Indicators Detected (if any)
""",
    agent=verifier,
    tools=[FinancialDocumentTool()],
    async_execution=False,
)
