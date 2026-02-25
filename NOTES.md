# Bugs and fixes

## System information

- Python 3.11.12
- pip 25.0.1
- Using `venv` for virtual enviornment

## 1. Dependency conflicts

- There was serious dependency version conflicts aross multiple dependencies in the `requirements.txt` file.
- To fix it, I removed all the hard-coded versions on the `requirements.txt` file (except for `crewai` as stated in the `requirements.txt` file) and ran the following command to let `pip` choose the right dependency version:

```sh
pip install -r requirement.txt
```

- And then to get the actual versions of the dependencies back, I ran the following command:

```sh
pip freeze > requirements.txt
```

## 4. Missing Dependencies

- `python-multipart` was missing and was installed

## 3. Import errors

```diff
# agents.py

- from crewai.agents import Agent
+ from crewai import Agent
```

```diff
# tools.py

- from crewai_tools.tools.serper_dev_tool import SerperDevTool
+ from crewai_tools.tools.serper_dev_tool.serper_dev_tool import SerperDevTool
```

## 4. LLM was missing

```diff
# agents.py

### Loading LLM
- llm = llm
+ llm = LLM(
+     model="groq/llama-3.2-90b-text-preview",
+ )

```

## 5. `uvicorn` reload issue

- Issue:

```sh
WARNING:  You must pass the application as an import string to enable 'reload' or 'workers'.
```

- To enable hot-reloading, I fixed it by:

```diff
# main.py

if __name__ == "__main__":
    import uvicorn
-   uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
+   uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
```

## 6. Incorrect tool defination

- The tools defined in `tools.py` were not in-line with the way tools are supposed to be defined in CrewAI
- CrewAI expects the tools to be of a `BaseTool` type with the fiels `name` and `description`. It also expects a override for the `_run` method for running the tool logic. Hence fixed the code

## 7. Variable naming issue

- The FastAPI endpoint function `analyze_financial_document`(`main.py`) was conflicting with the name of the task `analyze_financial_document`(`task.py`). Updated the task name to `analyze_financial_document_task`

## 8. Missing document reader

- Document Reader was missing in the tool, so I installed the following:

```sh
pip install langchain langchain-community pypdf
```

- And used it like this:

```diff
# tools.py

from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(path)

- docs = Pdf(file_path=path).load()
+ docs = loader.load()
```

## 9. Incorrect file wire-up

- The file is being uploaded by the service, but not sent to the LLM. Hence, sending the file to the CrewAI services as required using

```diff
- result = financial_crew.kickoff({'query': query})
+ result = financial_crew.kickoff({'query': query, 'file_path': file_path})
```

- Additionally, removing the default parameter of `data/sample.pdf` in the tool function to make sure the file is sent down the tool calls correctly

## 10. Prompting fixes

- The `financial_analyst` agent wasn't accepting the file path. On the other hand, it was hallucinating with random gibberish. Fixed the same by adjusting the prompt.
- Other tools were impletemented and agent behaviour modified
- Everything was wired up into the `financial_crew`
