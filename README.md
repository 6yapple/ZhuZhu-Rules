# ZhuZhu-Rules

为 Egern 分开维护 AI 与海外 TikTok 的补充域名。保留现有主规则集，按需单独订阅下面的文件。

| 文件 | 用途 | 建议策略 |
| --- | --- | --- |
| [AI.yaml](https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Egern/AI.yaml) | AI 工具、模型服务与智能助手 | `Ai策略` |
| [TikTok.yaml](https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Egern/TikTok.yaml) | 海外 TikTok 接口、分发与部分商城资源 | `TK` |

## 接入 Egern

将下列两项合并到现有 `rules` 列表。策略名须与客户端一致。示例每 6 小时检查一次更新。

```yaml
- rule_set:
    name: AI 补充
    match: https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Egern/AI.yaml
    policy: Ai策略
    update_interval: 21600
    disabled: false
- rule_set:
    name: 海外 TikTok 补充
    match: https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Egern/TikTok.yaml
    policy: TK
    update_interval: 21600
    disabled: false
```

建议放在现有 AI 与 TikTok 专项规则之后、通用代理与直连规则之前。保留抖音直连和 Trae、MarsCode 的优先匹配。首条命中生效，补充集不会纠正更早的错误命中。

## 收录范围

参考 [iBL3ND 的混合清单](https://github.com/IBL3ND/rule/blob/main/Ai-Tk.yaml) 查找候选域名，分别核实用途与现有覆盖。按服务用途筛选，不整份镜像。感谢上游维护者。

- `domain_set` 只匹配指定主机。商城静态资源只收录逐个核对的主机。
- `domain_suffix_set` 匹配根域及其子域。共享平台、整段 IP、ASN、泛关键词和加密货币服务不自动收录。
- 上游删除或用途发生变化时先复核。可在 [提交记录](https://github.com/6yapple/ZhuZhu-Rules/commits/main/) 查看历史版本。

如需停用，在客户端关闭对应补充项即可。请勿在公开反馈中包含私人配置、订阅地址、令牌或证书。
