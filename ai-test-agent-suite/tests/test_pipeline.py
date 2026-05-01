from core.context import TaskContext
from agents.case_agent import CaseGenerationAgent
from agents.api_agent import ApiAutomationAgent
from agents.bug_agent import BugAnalysisAgent


def test_agents_generate_outputs():
    context = TaskContext(
        project_name="demo",
        requirement="用户登录功能",
        api_spec="POST /api/login",
        failure_log="status=500",
    )

    context = CaseGenerationAgent().run(context)
    context = ApiAutomationAgent().run(context)
    context = BugAnalysisAgent().run(context)

    assert "测试用例" in context.test_cases
    assert "pytest" in context.api_test_code
    assert "缺陷分析" in context.bug_analysis
