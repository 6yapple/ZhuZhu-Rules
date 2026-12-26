# ZhuZhu-Rules

为 Egern、Surge 与 Clash / Mihomo 提供 AI 和海外 TikTok 的域名补充。选择对应客户端的一行即可。两个主题分别绑定策略，订阅地址保持不变。

| 客户端 | AI | 海外 TikTok |
| --- | --- | --- |
| Egern（维护源） | [AI.yaml](https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Egern/AI.yaml) | [TikTok.yaml](https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Egern/TikTok.yaml) |
| Surge | [AI.list](https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Surge/AI.list) | [TikTok.list](https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Surge/TikTok.list) |
| Clash / Mihomo | [AI.yaml](https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Clash/AI.yaml) | [TikTok.yaml](https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Clash/TikTok.yaml) |

## 维护和更新

仅编辑 [Rules/Egern](Rules/Egern) 中对应主题的 YAML。推送到 main 后，[GitHub Actions](https://github.com/6yapple/ZhuZhu-Rules/actions/workflows/build-rules.yml) 校验两个文件，按原顺序生成另外四份。相同内容不会产生新提交。客户端按自身刷新周期下载，示例均设置为 6 小时。源文件先发布，另外两端在构建成功后更新。

- 使用两个非空的列表，条目行以两个空格、短横线和一个空格开头。域名使用小写 ASCII，国际化域名使用 Punycode。支持单独一行的注释和空格后的行尾注释。
- `domain_set` 对应 `DOMAIN`，`domain_suffix_set` 对应 `DOMAIN-SUFFIX`。同名重复、后缀覆盖、跨主题重复或格式错误会中止构建，保留 Surge 和 Clash 上次成功的产物。Egern 源文件已经发布，错误需要在源文件中修复。
- 本地使用 Python 3.10+，无需安装依赖。在仓库根目录运行 `python3 -m unittest discover -s scripts` 和 `python3 scripts/build.py`。仅检查是否同步可运行 `python3 scripts/build.py --check`。也可在 Actions 页面选择 main 手动运行。
- 只同步公开域名。策略组名称、节点订阅、DNS 与证书都留在客户端。请将示例中的策略名替换为自己已有的组名。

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

## 接入 Surge

将下面两行放入现有 `[Rule]`，保留局域网、抖音直连和 Trae 等明确例外在前，通用分流和 FINAL 在后。旧配置若已有同一份补充快照，替换对应片段以便未来删除条目也能同步。

```ini
RULE-SET,https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Surge/AI.list,Ai策略,update-interval=21600
RULE-SET,https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Surge/TikTok.list,TK,update-interval=21600
```

## 接入 Clash / Mihomo

合并到现有同名字段，避免重复创建顶层键。采用 classical 类型和 YAML 格式。将两条规则插入现有规则列表，保留优先直连例外在前，兜底在后。

```yaml
rule-providers:
  zhuzhu-ai:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Clash/AI.yaml
    path: ./ruleset/zhuzhu-ai.yaml
    interval: 21600
  zhuzhu-tiktok:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/6yapple/ZhuZhu-Rules/main/Rules/Clash/TikTok.yaml
    path: ./ruleset/zhuzhu-tiktok.yaml
    interval: 21600
rules:
  - RULE-SET,zhuzhu-ai,AI 专线
  - RULE-SET,zhuzhu-tiktok,影音通信
```

## 收录范围

参考 [iBL3ND 的混合清单](https://github.com/IBL3ND/rule/blob/main/Ai-Tk.yaml) 查找候选域名，分别核实用途与现有覆盖。按服务用途筛选，不整份镜像。感谢上游维护者。

- `domain_set` 只匹配指定主机。商城静态资源只收录逐个核对的主机。
- `domain_suffix_set` 匹配根域及其子域。共享平台、整段 IP、ASN、泛关键词和加密货币服务不自动收录。
- 上游删除或用途发生变化时先复核。可在 [提交记录](https://github.com/6yapple/ZhuZhu-Rules/commits/main/) 查看历史版本。

如需停用，在客户端关闭对应补充项即可。请勿在公开反馈中包含私人配置、订阅地址、令牌或证书。
