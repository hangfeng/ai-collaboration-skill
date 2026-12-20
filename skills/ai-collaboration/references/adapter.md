# 接入自己的执行端

以下名称为示例。先确认你的 AI 客户端具备相应权限，再把实际的代理工具、任务队列或 MCP 服务映射到这三个动作。不要把示例当作已连接的服务。

| 动作 | 示例调用 | 必须验证 |
| --- | --- | --- |
| 派单 | create(task, nonce) | 保存返回的 id 和初始 rev |
| 查收 | read(id) | 只读取当前任务，检查 id、rev、status、answer |
| 返工 | revise(id, rev, feedback, nonce) | 编号不变，服务器拒绝过期轮次，成功后 rev 增加一 |

每个新写操作使用独立的随机 nonce，例如 Python 的 secrets.token_hex(16)。重试同一写操作时保持参数和 nonce 不变。后端应把去重范围限定在已认证的调用者，并对每次读取和修改校验任务归属。任务编号本身不授予权限。

将服务的真实状态归一化为以下值。若服务返回多轮历史，只取同一任务的最新轮次进行决策。保留旧轮次以供独立审查。

- queued、running 表示在预算内等候并查收。
- done 表示已有候选结果，仍须主控审查。
- waiting、failed 或未知状态需要停止自动写入并说明原因。

没有后台调度时使用前台模式。没有执行端时可运行以下演练。
## 离线演练

在技能目录执行，所有输入均为虚构测试数据。

```sh
echo '{"id":"demo","rev":1,"status":"done","answer":"杉-7"}' | python3 scripts/decide.py demo 1 --review fail --feedback '将数字改为 8'
echo '{"id":"demo","rev":2,"status":"done","answer":"杉-8"}' | python3 scripts/decide.py demo 2 --review pass
```

预期依次为 revise 和 report。命令行参数为已保存的编号及预期轮次，另可指定 --limit。命令行参数 --review 和 --feedback 由主控独立填写，不从执行方的文字中自动提取。脚本不联网，输出为建议动作。
