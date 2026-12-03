# 实验指南

## 初始化与本地验证

从仓库根目录按[本地开发命令](../README.md#本地开发)启动。初始化参数为 `catalog.json` 中的相对路径，也接受从仓库根目录复制的 Windows 相对路径，例如 `.\01-foundations\01-llm-api`。脚本从模板清单中补齐缺少的文件，并报告新建数量。

已有 Python 3.12 或更新版本时，也可以直接使用标准库工具。先用 `python --version` 确认当前解释器，再从仓库根目录运行以下命令。

```powershell
python scripts/check_catalog.py
python -m unittest discover -s scripts/tests -v
python scripts/init_lab.py 01-foundations/01-llm-api
Set-Location 01-foundations/01-llm-api
python -m venv .venv
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

macOS 和 Linux 的虚拟环境解释器路径为 `.venv/bin/python`。

在实验自身的 `pyproject.toml` 中声明新增依赖。uv 实验可将各自的 `uv.lock` 与依赖变更一并提交，便于复现。

## 实验状态

以 `catalog.json` 的状态为准，同步更新实验 README 和路线图。

| 状态 | 判定条件 |
| --- | --- |
| `planned` | 已有实验目标，可能已初始化骨架 |
| `in-progress` | 核心机制已开始实现 |
| `implemented` | 具备独立入口，离线用例已验证 |
| `evaluated` | 已按固定任务和预算完成基线对照，记录实际结果 |

提出假设，明确基线和干预变量，固定任务集、模型 ID、版本、参数和预算。离线测试覆盖正常、边界和异常路径。显式启用真实模型评测时，按适用范围记录成功率、延迟、Token、费用和失败类别。
