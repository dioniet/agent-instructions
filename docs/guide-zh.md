# 使用说明与取舍

中文和英文版本分别存放在 `prompts/zh/` 和 `prompts/en/`。每个入口复制对应的一份。英文版也用用户提问或指定的语言回答，保留两种中文反例以便识别原句。

## 模型与语言

对以中文提问、中文交付且特别在意中文套话的使用方式，GPT-6.1 Sol、GPT-6.2 Sol、GPT-6.2 Astra、MiniMax M4 和 DeepSeek V4 Pro 均推荐中文版。当需求、评审和交付长期使用英语时，这些模型均推荐英文版。仓库里出现英文代码标识符，本身不足以决定指令语言。

OpenAI 的多语言说明建议尽可能保持指令语言一致。其公开目录可核对 GPT-6 Astra 和 GPT-6.1 Sol，未核实到独立的 GPT-6.1 Astra 条目。若客户端显示这个名称，同样按任务语言选择。[OpenAI 多语言说明](https://help.openai.com/en/articles/6742369-how-can-i-use-the-openai-api-with-text-in-different-languages) · [模型目录](https://developers.openai.com/api/docs/models/all)

上述选择依据是你的使用语言和需要约束的表达。MiniMax 与 DeepSeek 的官方资料给出各自任务评测。在查到的资料中，缺少这些具体模型在相同客户端、相同任务上只切换本套中英文指令的对照。NAACL 2025 的跨语言研究也发现，控制翻译偏差后，英文指令的优势随任务变化。这项语言推荐依据任务语言。本目录另有 GPT-6.2 Sol 的[行为测试](../test-cases/results/report.md)。[MiniMax M4](https://www.minimax.io/blog/m4) · [DeepSeek V4 Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) · [跨语言对照研究](https://aclanthology.org/2025.naacl-short.55/)

## 原版哪些内容值得常驻

- **怎么说。** 先给答案，用常用词和短句，直接说做了什么、结果怎样。几句说得清的事就直接写。省掉“我再补一个”“我顺手补上”这类话，进度和回执也一样。比较时按同一指标分别说两方，照录引文和代码，如实说失败、缺失和未知。
- **开工边界。** 从实际入口和调用方确定要改的行为及应保留的语义。新增边界与数值须有依据，局部等价修正按最小范围做。缺值或状态语义未定时，评审指出待确认的契约，实施前先问。例如，指出缺省 `enabled` 的含义待定，实施时由契约或用户确定。
- **数据完整性与未确认状态。** 对要求完整的结果，取前 N 项须报错或标记不完整。分页接口按约定返回一页。写入超时后，保留未确认状态及相关约束，按契约确认后再释放。重试须同时有次数或时限依据及重复执行安全的证据。
- **兜底准入。** Codex 两版保留七项准入条件，WorkBuddy 指令也保留压缩写法。调用方须能识别失败。例如，接口要求返回当前查询结果时，返回旧快照加一条服务端日志仍会违反契约。错误上抛、沿用快照、暂停依赖动作和加入告警均按各自的接口语义、触发依据和授权判断。
- **自审与验证。** 按调用方看到的后果检查本次新增的上限、截断、跳过、采样、缺省值、降级、超时、TTL、自动清理和释放。`MAX_`、`take`、`unwrap_or` 是检查线索。从正常入口验证，超常规模测试用于批量或容量改动。

长版用 Markdown 标题划分表达、授权、交付和代码。短字段保留触发条件、动作与停止条件。公开提示词指南建议用标题表达层级、用输入输出示例传达模式。mini-SWE-agent 提供了区分任务范围和验证的公开样本，项目报告的 SWE-bench Verified 解题率超过 74%。工程上下文研究中的成本和完成率属于相应实验，不能据此给本套规则估算提升幅度。[OpenAI 提示词指南](https://developers.openai.com/api/docs/guides/prompt-engineering) · [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) · [AGENTS.md 实证研究](https://arxiv.org/abs/2602.11988)

界面文案沿用按用户需要决定提示文字的原则。[OpenAI 前端提示词](https://developers.openai.com/api/docs/guides/frontend-prompt) · [DWP 提示文字指南](https://design-system.dwp.gov.uk/guidance/hint-text)

## 文件与长度

- ChatGPT 桌面端或网页版 → ChatGPT。[中文](../prompts/zh/chatgpt.txt) 552 字符，[英文](../prompts/en/chatgpt.txt) 1,476 字符。
- ChatGPT 桌面端 → Codex。[中文](../prompts/zh/codex-cloud.txt) 3,106 字节，[英文](../prompts/en/codex-cloud.txt) 3,590 字节。
- ChatGPT 桌面端 → AGENTS.md。[中文](../prompts/zh/codex-local.md) 3,106 字节，[英文](../prompts/en/codex-local.md) 3,589 字节。
- WorkBuddy → 给 WorkBuddy 的指令。[中文](../prompts/zh/workbuddy-instructions.txt) 629 字符，[英文](../prompts/en/workbuddy-instructions.txt) 1,486 字符。
- WorkBuddy → 人设设定。[中文](../prompts/zh/workbuddy-persona.txt) 93 字符，[英文](../prompts/en/workbuddy-persona.txt) 299 字符。

字符计数包含末尾换行。本包受字符限制的文件按 UTF-16 代码单元计数，字节数按 UTF-8 计算。ChatGPT 官方上限为 Free、Go 1,500 字符，Plus、Pro、Enterprise、Business、Education 5,000 字符。两种语言均按 1,500 适配。[ChatGPT 自定义指令](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)

Codex Cloud 栏按字节校验，已核对的本机客户端版本为 26.1120.50957，有效值随配置变化。本机 AGENTS.md 栏编辑所选计算机的指令。项目指令默认合计读取预算为 32 KiB。Codex 通常从 Git 根向当前目录查找项目指令，独立子仓库可能读不到上层 Projects 文件。[Codex 指令发现规则](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

腾讯官方 WorkBuddy 5.11.3 macOS 客户端的指令字段上限为 1,500 个 UTF-16 代码单元。检查的人设保存路径未见单独长度校验，官网未查到固定值。回复下方的独立推荐项由“个性化 → 对话后续推荐”控制。[腾讯系统设置](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Setting) · [官方版本目录](https://www.workbuddy.cn/docs/workbuddy/Download-History)
