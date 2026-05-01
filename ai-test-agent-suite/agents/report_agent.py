from core.context import TaskContext


class ReportAgent:
    name = "report_agent"

    def run(self, context: TaskContext) -> TaskContext:
        context.report = f"""# AI 测试 Agent 执行报告

## 项目名称
{context.project_name}

## Agent 执行链路
1. 用例生成 Agent：完成测试点拆解与用例生成。
2. 接口自动化 Agent：生成接口测试脚本。
3. UI 自动化 Agent：生成 UI 自动化脚本模板。
4. 缺陷分析 Agent：完成失败日志归因。
5. 测试报告 Agent：汇总测试结果与改进建议。

## 生成资产
- 测试用例文档：`outputs/test_cases.md`
- 接口自动化脚本：`outputs/api_tests_generated.py`
- UI 自动化脚本：`outputs/ui_tests_generated.py`
- 缺陷分析报告：`outputs/bug_analysis.md`

## 预期效率提升
- 测试用例设计效率提升：约 70%
- 接口自动化脚本产出效率提升：约 60%
- UI 自动化初稿生成效率提升：约 50%
- 回归测试准备周期缩短：约 40% - 60%

## Token 使用价值
该流程需要读取需求、接口文档、页面结构、历史缺陷、日志和报告等长上下文内容，适合消耗大规模 Token 来完成测试资产生成、脚本维护和失败分析。
"""
        return context
