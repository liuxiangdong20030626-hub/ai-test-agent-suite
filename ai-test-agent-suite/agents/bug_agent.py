from core.context import TaskContext


class BugAnalysisAgent:
    name = "bug_analysis_agent"

    def run(self, context: TaskContext) -> TaskContext:
        context.bug_analysis = f"""# 缺陷分析报告

## 输入日志
```text
{context.failure_log.strip()}
```

## 初步结论
接口返回 500 错误，疑似为后端登录服务在处理空密码或异常用户状态时未进行完整参数校验。

## 可能原因
1. 登录参数校验缺失。
2. 用户状态查询为空时未处理 None 值。
3. Token 生成服务异常未被捕获。
4. 测试环境数据库存在脏数据。

## 建议修复
- 在 Controller 层增加必填参数校验。
- 在 Service 层补充异常捕获。
- 对登录失败、账号锁定、Token 生成失败分别返回明确错误码。
- 将该问题加入 P0 回归用例集合。
"""
        return context
