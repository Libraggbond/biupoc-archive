---
title: 'telegram-bot-token: Telegram Bot Token'
cve: ''
severity: 高危
type: ''
vendor: telegram
product: Telegram Bot Token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/telegram/telegram-bot-token.yaml
biupoc_url: https://poc.biu.life/ti/mWwyu7U1WJiXt9xq07DXt5yEOWJi5_r9CXFqP0FaQSsHpXEJxZ-BvA-EWHJVNV6AlOEgLosh
references:
- https://core.telegram.org/bots/tutorial
- https://core.telegram.org/bots/api
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/telegrambot_bot_token
- https://help.superchat.com/en/articles/14901-how-do-i-get-the-telegram-token-or-bot-id
- https://gist.github.com/nafiesl/4ad622f344cd1dc3bb1ecbe468ff9f8a
- https://docs.n8n.io/integrations/builtin/credentials/telegram/
- https://apps.make.com/telegram
- https://docs.redhuntlabs.com/docs/exposure-risks/credentials/telegram_bot_token
- https://www.youtube.com/watch?v=MJTllUVLrvk
- https://www.youtube.com/watch?v=t6Wjc_Qlr_0
---

# telegram-bot-token: Telegram Bot Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mWwyu7U1WJiXt9xq07DXt5yEOWJi5_r9CXFqP0FaQSsHpXEJxZ-BvA-EWHJVNV6AlOEgLosh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Telegram Bot Token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: telegram-bot-token

info:
  name: Telegram Bot Token
  author: DhiyaneshDK
  severity: high
  reference:
    - https://github.com/praetorian-inc/noseyparker/blob/main/crates/noseyparker/data/default/builtin/rules/telegram.yml
    - https://core.telegram.org/bots/api
    - https://core.telegram.org/bots/features#botfather
  metadata:
    verified: true
    max-request: 2
    vendor: telegram
    product: telegram
  tags: telegram,token,exposure,vuln,third-party

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: regex
        part: body
        name: token
        regex:
          - '\b(\d+:AA[a-zA-Z0-9_-]{32,33})'
        internal: true

  - raw:
      - |
        @Host: https://api.telegram.org:443
        GET /bot{{token}}/getMe HTTP/1.1
        Host: api.telegram.org

    disable-path-automerge: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "is_bot") && contains(body, "can_join_groups")'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 490a00463044022017174651862476b636b6e5a9a6b98d269285ccb110d7f80a72579155ed358e72022056354e8f0d49393b362ec85a6dff40bd2258c8c17081a2a40167cd529891df95:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_telegram-bot-token-telegram-bot-token.yaml`](../../pocs/2025/2025_telegram-bot-token-telegram-bot-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/telegram/telegram-bot-token.yaml
- https://core.telegram.org/bots/tutorial
- https://core.telegram.org/bots/api
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/telegrambot_bot_token
- https://help.superchat.com/en/articles/14901-how-do-i-get-the-telegram-token-or-bot-id
- https://gist.github.com/nafiesl/4ad622f344cd1dc3bb1ecbe468ff9f8a
- https://docs.n8n.io/integrations/builtin/credentials/telegram/
- https://apps.make.com/telegram
- https://docs.redhuntlabs.com/docs/exposure-risks/credentials/telegram_bot_token
- https://www.youtube.com/watch?v=MJTllUVLrvk
- https://www.youtube.com/watch?v=t6Wjc_Qlr_0
