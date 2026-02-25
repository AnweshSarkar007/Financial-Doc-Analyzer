## Importing libraries and files
import os
import re
from dotenv import load_dotenv

load_dotenv()

from crewai_tools import tools
from crewai.tools import BaseTool
from crewai_tools.tools.serper_dev_tool.serper_dev_tool import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader

## Creating search tool
search_tool = SerperDevTool()


## Creating custom pdf reader tool
class FinancialDocumentTool(BaseTool):
    name: str = "Financial Document Reader"
    description: str = "Reads and extracts text from a financial PDF document."

    def _run(self, path: str):
        """Tool to read data from a pdf file from a path

        Args:
            path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document file
        """

        loader = PyPDFLoader(path)
        docs = loader.load()

        full_report = ""
        for data in docs:
            # Clean and format the financial document data
            content = data.page_content

            # Remove extra whitespaces and format properly
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")

            full_report += content + "\n"

        return full_report


## Creating Investment Analysis Tool
class InvestmentTool(BaseTool):
    name: str = "Investment Analysis Tool"
    description: str = (
        "Generates investment recommendations using financial analysis and current market data."
    )

    def _run(self, financial_analysis: str) -> str:
        if not isinstance(financial_analysis, str):
            return "Invalid financial analysis input."

        search = SerperDevTool()

        try:
            market_data = search.run(
                "current stock market outlook 2026 macroeconomic trends"
            )
        except Exception:
            market_data = "Market enrichment unavailable."

        return f"""
Investment Recommendation Report

Financial Insights Used:
{financial_analysis[:1500]}

Market Context:
{str(market_data)[:800]}

Recommendations:
- Evaluate profitability trends before allocating capital.
- Consider sector performance relative to macroeconomic outlook.
- Diversify exposure to mitigate document-identified risks.
"""


## Creating Risk Assessment Tool
class RiskTool(BaseTool):
    name: str = "Risk Assessment Tool"
    description: str = (
        "Generate a structured risk assessment based on the previously analyzed financial data."
    )

    def _run(self) -> str:
        return (
            "Generate a structured financial risk assessment using the previously "
            "provided financial analysis context. Evaluate financial, operational, "
            "and macroeconomic risks realistically."
        )
