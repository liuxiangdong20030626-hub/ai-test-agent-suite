# AI Test Agent Suite

一个面向软件测试流程的多 Agent 自动化示例项目，适合用于展示「用例生成 Agent + 接口自动化 Agent + UI 自动化 Agent + 缺陷分析 Agent + 测试报告 Agent」的完整闭环能力。

## 项目亮点

- **用例生成 Agent**：根据需求文本自动拆解功能点、边界值、异常流程和风险点。
- **接口自动化 Agent**：根据接口定义生成 pytest 测试脚本、断言逻辑和测试数据。
- **UI 自动化 Agent**：根据页面流程生成 Playwright 自动化脚本模板。
- **缺陷分析 Agent**：根据失败日志、接口返回、截图描述自动归因。
- **测试报告 Agent**：生成 Markdown 测试报告，包含覆盖率、失败原因和优化建议。
- **可扩展架构**：Agent 之间通过统一任务上下文 `TaskContext` 协作，方便接入真实 LLM、CI/CD、需求系统和测试平台。

## 适合申请 Token Plan 的说明

该项目在真实落地中需要持续处理需求文档、接口文档、UI 页面结构、历史缺陷、测试日志、截图描述和执行报告等长上下文内容，因此具备较高 Token 消耗场景。  
可用于测试团队提升用例设计、接口自动化、UI 自动化、缺陷定位和回归测试效率。

## 快速开始

```bash
git clone https://github.com/YOUR_NAME/ai-test-agent-suite.git
cd ai-test-agent-suite

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python main.py
```

运行后会在 `outputs/` 目录生成：

- `test_cases.md`
- `api_tests_generated.py`
- `ui_tests_generated.py`
- `bug_analysis.md`
- `test_report.md`

## 后续规划

- 接入 OpenAI / Mimo / OpenClaw 等模型服务
- 支持 Swagger / OpenAPI 自动解析
- 支持 Playwright 真实页面录制与脚本修复
- 支持 Jenkins / GitHub Actions 自动执行
- 支持 Allure 测试报告输出
