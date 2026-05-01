from pydantic import BaseModel


class TaskContext(BaseModel):
    project_name: str
    requirement: str
    api_spec: str
    failure_log: str

    test_cases: str = ""
    api_test_code: str = ""
    ui_test_code: str = ""
    bug_analysis: str = ""
    report: str = ""
