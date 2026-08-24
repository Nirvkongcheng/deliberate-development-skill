# Deliberate Development Skill

[English](README.md)

`deliberate-development` 是一个遵循 [Agent Skills](https://agentskills.io) 开放格式、与厂商无关的软件开发工作流 Skill。它帮助智能体先理解需求和规划方案，再基于当前证据实施、定位问题并完成交付验证。

## 它解决什么问题

- 在有意义的功能开发或改动前，先给出简洁的开发说明。
- 对可能过时的技术、API、依赖与数据，优先使用一手资料进行核验。
- 对重要歧义、假设和技术取舍保持坦诚，并在需要时主动澄清。
- 只修改达成目标所需的代码，避免无关重构和误触其他文件。
- 用可复现的证据定位 Bug，而不是连续尝试无根据的改动。
- 在交付前运行与改动相匹配的测试、构建、类型检查或真实用户流程验证。
- 将用户重复提出的长期偏好保存在工作区内，同时支持用户在当前任务中临时覆盖。

本 Skill 不会自行获得网络、仓库或部署权限；只有在宿主智能体具备相应能力且已获授权时，才会使用这些能力。

## 使用方式

将完整的 `deliberate-development` 目录提供给支持 Agent Skills 格式的智能体宿主。不同宿主使用不同的 Skill 发现目录，请遵循该宿主的安装说明，或直接让智能体加载 `SKILL.md`。

```text
deliberate-development/
├── SKILL.md
├── references/
└── scripts/
```

该包遵循开放格式：`SKILL.md` 提供 YAML 元数据和主要指令；`references/` 与 `scripts/` 是可选且可移植的按需资源。参见 [Agent Skills specification](https://agentskills.io/specification)。

## 目录说明

```text
SKILL.md                                  Skill 元数据与核心工作流
references/planning-template.md           开发说明模板
references/research-protocol.md           当前信息研究流程
references/debugging-and-verification.md  Bug 定位与交付验证流程
references/preference-file-format.md      长期偏好文件格式
scripts/validate_skill.py                 无第三方依赖的结构校验脚本
examples/                                 功能请求与 Bug 修复示例
```

`SKILL.md` 会按任务需要引用相应的参考文档，避免每次都加载所有细节。

## 长期偏好

当用户第二次提出语义相近、可复用的要求时，Skill 会将其标准化后记录在：

```text
<workspace>/.deliberate-development-preferences.md
```

该文件仅保存工作区级、长期有效的偏好；不会保存密钥、个人隐私或一次性任务细节。用户可明确说明“此任务不使用该要求”，作为当前任务或会话的临时覆盖。

## 验证

仓库自带校验脚本，只依赖 Python 标准库：

```bash
python scripts/validate_skill.py
```

它会检查 Agent Skills 元数据约定、引用文件与常见未完成脚手架；它不能替代对智能体决策质量的实际评审。

## 许可证

本项目采用 [MIT License](LICENSE)。
