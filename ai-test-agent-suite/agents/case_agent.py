from core.context import TaskContext


class CaseGenerationAgent:
    name = "case_generation_agent"

    def run(self, context: TaskContext) -> TaskContext:
        context.test_cases = f"""# 测试用例设计

## 需求摘要
{context.requirement.strip()}

## 核心测试场景

| 编号 | 场景 | 前置条件 | 操作步骤 | 预期结果 | 优先级 |
|---|---|---|---|---|---|
| TC-001 | 用户正常登录 | 用户已注册 | 输入正确账号密码并点击登录 | 登录成功并进入首页 | P0 |
| TC-002 | 密码错误登录 | 用户已注册 | 输入正确账号和错误密码 | 提示账号或密码错误 | P0 |
| TC-003 | 空账号登录 | 无 | 账号为空，输入密码后点击登录 | 提示账号不能为空 | P1 |
| TC-004 | 空密码登录 | 无 | 输入账号，密码为空后点击登录 | 提示密码不能为空 | P1 |
| TC-005 | 多次失败锁定 | 用户连续输错密码 | 连续输错密码 5 次 | 账号进入短暂锁定状态 | P1 |
| TC-006 | Token 过期访问 | 登录态已过期 | 使用过期 Token 调用用户信息接口 | 返回 401 未授权 | P0 |

## 风险点
- 登录接口异常可能影响全站访问。
- Token 过期策略不清晰会造成安全风险。
- UI 表单校验与后端校验可能不一致。
"""
        return context
