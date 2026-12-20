# AI 双向协作 · AI Collaboration

让一个 AI 派单给另一个 AI，按同一编号查收、独立验收、返工并汇报。支持前台运行和可选的一次性后台接续。

A portable Agent Skill for delegating a task, checking the result independently and requesting revisions on the same task. Bring your own authorized worker and scheduler. The offline helper has no network dependencies.

## 快速体验

无需 API 密钥或外部服务。在仓库根目录运行以下命令，模拟一份不满足要求的候选答案。

```sh
echo '{"id":"demo","rev":1,"status":"done","answer":"杉-7"}' | python3 skills/ai-collaboration/scripts/decide.py demo 1 --review fail --feedback '改为杉-8'
```

脚本会建议在原编号上返工。去掉审查参数后只会提示主控审核。参见[两轮演练](skills/ai-collaboration/references/adapter.md#离线演练)。

## 使用

1. 解压后找到 [skills/ai-collaboration](skills/ai-collaboration)。支持 Agent Skills 的客户端可将整个目录复制到自己的技能目录。例如 Codex 使用 `~/.agents/skills/ai-collaboration`，Claude Code 使用 `~/.claude/skills/ai-collaboration`。已有同名技能时先比较内容。重新打开会话并确认技能可见。
2. 其他 AI 或普通聊天可读取 [SKILL.md](skills/ai-collaboration/SKILL.md) 作为指令，并提供 [接口说明](skills/ai-collaboration/references/adapter.md)。不要假定聊天客户端会自动安装 ZIP。
3. 接入你自己的授权工具。仓库提供操作规则和离线检查脚本。实际派单需要自备执行端，后台接续还需要可用的调度器。

示例请求

> 使用 $ai-collaboration，将这段公开说明交给指定执行方压缩为 80 字以内，保留日期和地点。你独立检查，必要时在同一任务返工，最多三轮。若支持后台，安排一次复查并回到本对话汇报。

## 离线测试

在仓库根目录使用 Python 3.9 或更高版本，无第三方依赖。

```sh
python3 -B -m unittest discover -s tests -v
```

测试覆盖轮次、状态、预算和执行方伪造审查结论。脚本只建议下一步，不运行模型或调度任务。真实接入需另测发送、回读、修改和最终送达。尚未在所有 AI 客户端验证。
