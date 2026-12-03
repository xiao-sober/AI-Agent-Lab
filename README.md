# AI-Agent-Lab

个人 AI Agent 技术实验室，涵盖 Agent 核心机制、设计模式、应用实践、基础设施及自动化评测，从零实现、独立实验、持续验证。

先实验，后抽象，再集成。50 个实验方向均处于规划状态。

## 技术栈

仓库目前提供实验目录、初始化脚本和可从终端运行的 Python 实验模板。

- **运行与依赖**由 Python 3.12 和标准库支持。实验通过各自的 `pyproject.toml` 声明依赖，模板的依赖列表为空。本地开发推荐 `uv`，也可使用标准库 `venv`。 [Python 实验模板](templates/python-lab/pyproject.toml)
- **实验目录与文档**使用 JSON 记录实验元数据，以 Markdown 编写实验说明、设计和实验记录。 [实验目录](catalog.json) · [实验指南](docs/experiment-guide.md)
- **离线测试**使用 `unittest`。GitHub Actions 配置了 Windows 和 Ubuntu 两套检查环境。 [CI 配置](.github/workflows/ci.yml)

## 目录
- [基础能力](01-foundations/)：8 项
- [设计模式](02-agent-patterns/)：9 项
- [应用实践](03-agent-applications/)：10 项
- [基础设施](04-agent-infrastructure/)：10 项
- [实验研究](05-agent-research/)：7 项
- [框架对照](06-framework-comparison/)：6 项

## 本地开发

模板要求 Python 3.12 或更新版本，仓库基线使用 3.12。推荐用 uv 显式选择版本，避免 Windows 的 `python` 命令指向其他版本。若 uv 尚无该解释器且允许联网，可先运行 `uv python install 3.12`。

在仓库根目录运行与 CI 对应的离线检查。骨架烟测在临时目录中执行，无需项目依赖或 API 密钥。

```powershell
uv run --offline --python 3.12 python scripts/check_catalog.py
uv run --offline --python 3.12 python -m unittest discover -s scripts/tests -v
```

开始一个实验时，先读它的 README，再初始化该目录。下面的命令以 `01.01 llm-api` 为例。

```powershell
uv run --offline --python 3.12 python scripts/init_lab.py 01-foundations/01-llm-api
Set-Location 01-foundations/01-llm-api
uv run --offline --python 3.12 python main.py
uv run --offline --python 3.12 python -m unittest discover -s tests -v
```

初始化只补齐缺少的骨架文件，重复执行会保留已有文件。每个实验独立管理依赖、虚拟环境和测试。路线图中的实验状态按实际实现和评测结果更新。

[路线图](ROADMAP.md) · [协作规范](AGENTS.md) · [实验指南及无 uv 用法](docs/experiment-guide.md) · [MIT License](LICENSE)
