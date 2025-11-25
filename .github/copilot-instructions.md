# Copilot Instructions for AI Coding Agents

**Overview**
- **Repo type**: 小型 Python 脚本仓库，当前可见主要脚本为 `day1.py` 和 `day2.py`（工作目录：`d:\代码开发\Microsoft VS Code\code`）。
- **State**: 原始/试验性代码，没有测试框架、包装脚本或依赖清单（`requirements.txt`/`pyproject.toml` 未发现）。

**Project Structure**
- **Files to inspect**: `day1.py`, `day2.py` — 所有业务逻辑都在这些顶层脚本中。
- **No packages**: 没有模块化包结构或服务边界要维护；新增功能时优先考虑把逻辑拆成可导入的模块。

**Run & Debug**
- **运行脚本**: 使用系统 Python，PowerShell 示例：
```
python .\day2.py
```
- **快速检查语法**: 在本地可使用 `python -m py_compile .\day2.py` 来捕获语法错误。
- **环境假设**: 默认只依赖标准库；在安装第三方包前请先征询维护者或在仓库根添加 `requirements.txt`。

**Patterns & Conventions (仓库可被发现的)**
- **单文件脚本风格**: 当前脚本把逻辑直接放在顶层（非函数/类封装）。AI agent 在做修改时应优先保持最小侵入性，除非明确重构同意。
- **中文注释/标记**: 源文件包含中文注释（例如 `#A:int整数`），可遵循现有注释语言。
- **错误示例频繁出现**: 代码中存在拼写错误、语法错误和命名不一致（见下节“示例问题”），在自动修改前先运行脚本或语法检查。

**Examples of Discoverable Issues (来自 `day2.py`)**
- **拼写/命名错误**: 例如 `exhange_rate_yen_usd` 应为 `exchange_rate_yen_usd`。
- **不匹配的引号/多余字符**: `print("Prpject members type:",type(project_members)" )` 中有多余或错位的引号。
- **错误的变量/语法**: `is completed=False` 不是合法标识符（空格）；应为 `is_completed = False`。
- **type() 调用错误**: `type(exhange_rate_yen_usd,type)` 语法错误，应为 `type(exchange_rate_yen_usd)`。
- **示例修复片段**: 将 `day2.py` 中相关段落替换为下列简洁、可运行的版本：
```
# A: int 整数
current_year = 2025
project_members = 5
print("Project members type:", type(project_members))

# B: float 浮点数
exchange_rate_yen_usd = 0.0068
gap = 3.75
print("Exchange rate type:", type(exchange_rate_yen_usd))

# D: boolean 布尔值
is_required = True
is_completed = False
print("Is required type:", type(is_required))

# E: Type Conversion 类型转换
score_text = "95"
score_int = int(score_text)
print(f"Score as integer: {score_int}, Type: {type(score_int)}")
```

**Guidance for AI Agents (how to act here)**
- **Run-before-change**: 在对脚本做修改前先用 `python -m py_compile` 或直接运行脚本捕获语法错误。
- **Minimal, safe edits**: 优先修复语法拼写和明显逻辑错误；大型重构（拆包/重命名）前请征求用户同意。
- **Document changes**: 修改时在 PR 或 commit message 中说明：修复类型、受影响文件、是否可能改变外部行为。
- **Do not add dependencies silently**: 如果需要引入第三方包，先在 issue/PR 中说明并请用户确认，然后创建 `requirements.txt`。

**Where to look next / Useful files**
- `day2.py`: 含多个可改进示例 — 优先修复语法/命名错误。
- `day1.py`: 检查是否包含可复用逻辑，评估是否适合抽成模块。

---

若需要，我可以：
- 自动修复 `day2.py` 中的语法与变量命名错误并运行一次语法检查（需确认是否直接提交）。
- 或者先生成一个小的 `README.md` 说明如何运行脚本并加入基本的 `requirements.txt`（如果需要第三方库）。

请告诉我你希望我先执行哪一步，或告知任何我应保留/避免更改的约束。
