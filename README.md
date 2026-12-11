# shadowrocket-rules

在 Shadowrocket 中添加 RULE-SET 时可使用下列订阅地址。主分支更新并通过校验后，地址会指向最新发布的规则文件。

- [Bybit](https://github.com/brainiackaler/shadowrocket-rules/releases/latest/download/Bybit.list)
- [Supercell](https://github.com/brainiackaler/shadowrocket-rules/releases/latest/download/Supercell.list)

提交前可在仓库根目录运行 `python3 scripts/check_rules.py`。每个文件至少要有一条 `DOMAIN` 或 `DOMAIN-SUFFIX` 规则，文件内的域名忽略大小写后不得重复。两项现有订阅均须保留。

拉取请求只做校验。合入主分支并通过校验后，发布任务会比对草稿附件与仓库文件的 SHA-256，全部一致才更新订阅。
