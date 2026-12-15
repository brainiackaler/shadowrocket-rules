# shadowrocket-rules

在 Shadowrocket 中添加 RULE-SET 时可使用下列订阅地址。地址指向最新正式发布的规则文件。

- [Bybit](https://github.com/brainiackaler/shadowrocket-rules/releases/latest/download/Bybit.list)
- [Supercell](https://github.com/brainiackaler/shadowrocket-rules/releases/latest/download/Supercell.list)

提交前可在仓库根目录运行 `python3 scripts/check_rules.py`。每个文件至少要有一条 `DOMAIN` 或 `DOMAIN-SUFFIX` 规则，文件内的域名忽略大小写后不得重复。两项现有订阅均须保留。

## 发布与回退

- 一次性迁移：排空旧任务，核对迁移 PR 检查，经批准合入 `main` 后从该合并提交创建 `release`。管理员导入 `.github/release-ruleset.json` 并核对严格的必需检查、PR、禁止强推与删除；文件本身不启用保护。不得重跑旧发版工作流。
- 从最新 `origin/release` 建任务分支，向 `release` 提同仓 PR；外部贡献可先投 `main`，维护者复核后移入同仓分支重测。等 `Release PR gate` 成功，确认 `Release / PR verification` 的 PR、源提交及基线未过期，解决讨论后 Squash 或 Merge。基线变动应更新分支再测。普通推送和合入 `main` 不发版。
- 真实合并提交复测后逐一比对草稿附件名称、数量、SHA-256 和目标提交，再将 `build-<SHA 前12位>` 设为最新。核对 `Release / production`、标签和上面两个订阅下载。失败先核查实际最新版本及草稿，不移动标签或覆盖已发布附件；回退用反向 PR 重新发布。需要同步默认分支时从 `release` 向 `main` 提 PR。
