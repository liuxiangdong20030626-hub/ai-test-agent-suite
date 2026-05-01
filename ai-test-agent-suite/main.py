from pathlib import Path

from core.context import TaskContext
from agents.case_agent import CaseGenerationAgent
from agents.api_agent import ApiAutomationAgent
from agents.ui_agent import UiAutomationAgent
from agents.bug_agent import BugAnalysisAgent
from agents.report_agent import ReportAgent


def read_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def main() -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    context = TaskContext(
        project_name="AI Test Agent Suite",
        requirement=read_text("examples/requirement.md"),
        api_spec=read_text("examples/api_spec.json"),
        failure_log=read_text("examples/failure_log.txt"),
    )

    agents = [
        CaseGenerationAgent(),
        ApiAutomationAgent(),
        UiAutomationAgent(),
        BugAnalysisAgent(),
        ReportAgent(),
    ]

    for agent in agents:
        context = agent.run(context)

    (output_dir / "test_cases.md").write_text(context.test_cases, encoding="utf-8")
    (output_dir / "api_tests_generated.py").write_text(context.api_test_code, encoding="utf-8")
    (output_dir / "ui_tests_generated.py").write_text(context.ui_test_code, encoding="utf-8")
    (output_dir / "bug_analysis.md").write_text(context.bug_analysis, encoding="utf-8")
    (output_dir / "test_report.md").write_text(context.report, encoding="utf-8")

    print("✅ Agent pipeline finished. Files generated in outputs/")


if __name__ == "__main__":
    main()
