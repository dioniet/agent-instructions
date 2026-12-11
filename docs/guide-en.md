# Usage and design choices

The English files are in `prompts/en/` and the Chinese files are in `prompts/zh/`. Use one version per field. The English instructions respond in the user's language or the language requested. They retain two short Chinese patterns to identify the actual wording to avoid.

## Language by model

For a user who asks questions in Chinese, expects Chinese deliverables, and wants precise control over Chinese phrasing, use the Chinese version for GPT-6.1 Sol, GPT-6.2 Sol, GPT-6.2 Astra, MiniMax M4, and DeepSeek V4 Pro. Use English on any of them when requests, reviews, and deliverables routinely use English. English identifiers in a codebase alone give little reason to switch.

OpenAI advises keeping instructions in a consistent language where possible. Its public catalog lists GPT-6 Astra and GPT-6.1 Sol. A separate GPT-6.1 Astra entry could not be verified. The same language choice applies to a client displaying that label. [OpenAI on multilingual prompts](https://help.openai.com/en/articles/6742369-how-can-i-use-the-openai-api-with-text-in-different-languages) · [OpenAI model catalog](https://developers.openai.com/api/docs/models/all)

These recommendations reflect the work and its language. MiniMax and DeepSeek publish task evaluations. The sources reviewed provide no matched comparison of these two instruction sets in the same clients on the named models. A NAACL 2025 study found that accounting for translation bias changed the observed advantage of English instructions across tasks. This recommendation follows the language of the task. A separate [behavioral test](../test-cases/results/report.md) covers GPT-6.2 Sol. [MiniMax M4](https://www.minimax.io/blog/m4) · [DeepSeek V4 Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) · [Cross-language study](https://aclanthology.org/2025.naacl-short.55/)

## Which original rules earned their place

- **How to write.** Answer first. Use familiar words, short sentences, and concrete verbs. Say what changed or what you found. A few sentences often do the job. Drop phrases like “I'll add one more thing” and “I went ahead and added,” including in updates and handoffs. Compare on the same measure and preserve quotations, code, and facts about failures or unknowns.
- **Scope before editing.** Trace the entry point and callers to determine what to change and preserve. Ground new boundaries and constants in evidence. Keep equivalent fixes local. If missing values or state transitions have undefined semantics, flag the gap in a review and ask before implementing. For example, flag the open meaning of a missing `enabled` field and get that meaning from the contract or the user before editing.
- **Data integrity and unconfirmed state.** When the contract requires every item, report an error or mark a truncated result incomplete. Honor the pagination contract. After a write times out, keep unconfirmed state and its constraints until the outcome is resolved under the contract. A retry needs a justified bound and evidence that repeating the operation is safe.
- **Fallbacks.** Both Codex versions retain the seven conditions for adding a fallback independently. The WorkBuddy instructions also retain them in compact form. Callers must be able to detect failure. If an interface requires the current query result, serving an old snapshot with a server-side log still violates that contract. Error propagation, snapshots, pauses, and alerts depend on the contract, the actual trigger, and authorization.
- **Review and verification.** Check the effect on callers of any changed limits, truncation, skips, sampling, defaults, fallbacks, timeouts, TTLs, and automatic cleanup or release. Identifiers such as `MAX_`, `take`, and `unwrap_or` are cues. Verify through a normal entry point and use above-typical inputs for batch or capacity changes.

Long versions use Markdown headings to separate wording, authority, deliverables, and code. Short fields keep the trigger, action, and stopping condition. OpenAI describes headings for hierarchy and examples for communicating a pattern. The public mini-SWE-agent prompt separates scope and verification, and the project reports over 74% on SWE-bench Verified. Repository-context research measures the cost and outcomes of its own experiments. It supplies no improvement estimate for these personal instructions. [OpenAI prompting guide](https://developers.openai.com/api/docs/guides/prompt-engineering) · [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) · [Repository-context study](https://arxiv.org/abs/2602.11988)

For interface copy, the reference prompts and design guidance favor text tied to a user need. [OpenAI frontend prompt](https://developers.openai.com/api/docs/guides/frontend-prompt) · [DWP hint text guidance](https://design-system.dwp.gov.uk/guidance/hint-text)

## Files and sizes

- ChatGPT desktop or web → ChatGPT. [English](../prompts/en/chatgpt.txt) 1,476 characters. [Chinese](../prompts/zh/chatgpt.txt) 552.
- ChatGPT desktop → Codex. [English](../prompts/en/codex-cloud.txt) 3,590 bytes. [Chinese](../prompts/zh/codex-cloud.txt) 3,106.
- ChatGPT desktop → AGENTS.md. [English](../prompts/en/codex-local.md) 3,589 bytes. [Chinese](../prompts/zh/codex-local.md) 3,106.
- WorkBuddy → Instructions. [English](../prompts/en/workbuddy-instructions.txt) 1,486 characters. [Chinese](../prompts/zh/workbuddy-instructions.txt) 629.
- WorkBuddy → Persona. [English](../prompts/en/workbuddy-persona.txt) 299 characters. [Chinese](../prompts/zh/workbuddy-persona.txt) 93.

Counts include the final newline. Character-limited files are counted in UTF-16 code units. Byte counts use UTF-8. ChatGPT documents 1,500 characters for Free and Go, and 5,000 for Plus, Pro, Enterprise, Business, and Education. Both language versions fit the lower limit. [ChatGPT custom instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)

The Codex Cloud field checks bytes in desktop version 26.1120.50957, with an effective limit that varies by configuration. The local AGENTS.md editor applies to the selected computer. The default combined project instruction discovery budget is 32 KiB. Discovery normally starts at the Git root, so a separate child repository can fall outside the parent Projects file's coverage. [Codex discovery rules](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

The official WorkBuddy 5.11.3 macOS client checks the instructions field against 1,500 UTF-16 code units. No separate persona limit was found in the inspected save path or official documentation. The personalization setting 对话后续推荐 controls suggested tasks displayed below a reply. [Tencent settings](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Setting) · [Official versions](https://www.workbuddy.cn/docs/workbuddy/Download-History)
