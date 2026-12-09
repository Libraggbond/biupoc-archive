---
title: 'slack-bot-token: Slack Bot token'
cve: ''
severity: 高危
type: ''
vendor: slack_archivebot_project
product: Slack Bot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/slack/slack-bot-token.yaml
biupoc_url: https://poc.biu.life/ti/fC6tP8UFovvvv8Mv1yH6WRI8YUm5AehVlepvBoi5kDLZe21U6ZH_KLEqBP1aPa5caNk
references:
- https://docs.slack.dev/authentication/tokens
- https://api.slack.com/tokens
- https://stackoverflow.com/questions/63786330/difference-between-slack-bot-and-app-tokens
- https://docs.celigo.com/hc/en-us/articles/7140655476507-How-to-create-an-app-and-retrieve-OAuth-token-in-Slack
- https://www.youtube.com/watch?v=JvUxqWJhHyI
- https://sfailabs.com/guides/how-to-get-slack-bot-token
- https://nango.dev/blog/how-to-get-slack-user-access-token-oauth/
- https://medium.com/slack-developer-blog/slack-tokens-what-they-are-how-theyre-used-and-how-to-keep-your-data-safe-ed1b00d2715a
- https://www.gitguardian.com/remediation/slack-bot-token
- https://www.suptask.com/blog/get-slack-token-for-bot-api
---

# slack-bot-token: Slack Bot token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fC6tP8UFovvvv8Mv1yH6WRI8YUm5AehVlepvBoi5kDLZe21U6ZH_KLEqBP1aPa5caNk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Slack Bot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: slack-bot-token

info:
  name: Slack Bot token
  author: nadino
  severity: high
  reference:
    - https://api.slack.com/authentication/token-types
  metadata:
    max-request: 1
    verified: true
    vendor: slack_archivebot_project
    product: slack_archivebot
  tags: exposure,token,slack,vuln,third-party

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
          - 'xoxb-[0-9A-Za-z\\-]{52}'
          - '(xoxb-[0-9]{10,13}\-[0-9]{10,13}[a-zA-Z0-9-]*)'
        internal: true

  - raw:
      - |
        @Host: https://slack.com:443
        POST /api/auth.test?pretty=1 HTTP/1.1
        Host: slack.com
        Origin: https://api.slack.com
        Content-Type: multipart/form-data; boundary=----WebKitFormBoundaryDL3VHEC7cFaxeAhK

        ------WebKitFormBoundaryDL3VHEC7cFaxeAhK
        Content-Disposition: form-data; name="content"

        null
        ------WebKitFormBoundaryDL3VHEC7cFaxeAhK
        Content-Disposition: form-data; name="token"

        {{token}}
        ------WebKitFormBoundaryDL3VHEC7cFaxeAhK--


    disable-path-automerge: true
    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - contains_all(body, "team_id", "user_id", "bot_id")
          - contains(content_type, "application/json")
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 490a0046304402203ceab841ab5f8b9bb02d757535f4cc4285c7a2e359a2f53f7d045b4e64702d9c022032b1b652d211ea8eb0dee5367fb5860b6aaaf91f3e96496d13cd8a674077bd37:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_slack-bot-token-slack-bot-token.yaml`](../../pocs/2025/2025_slack-bot-token-slack-bot-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/slack/slack-bot-token.yaml
- https://docs.slack.dev/authentication/tokens
- https://api.slack.com/tokens
- https://stackoverflow.com/questions/63786330/difference-between-slack-bot-and-app-tokens
- https://docs.celigo.com/hc/en-us/articles/7140655476507-How-to-create-an-app-and-retrieve-OAuth-token-in-Slack
- https://www.youtube.com/watch?v=JvUxqWJhHyI
- https://sfailabs.com/guides/how-to-get-slack-bot-token
- https://nango.dev/blog/how-to-get-slack-user-access-token-oauth/
- https://medium.com/slack-developer-blog/slack-tokens-what-they-are-how-theyre-used-and-how-to-keep-your-data-safe-ed1b00d2715a
- https://www.gitguardian.com/remediation/slack-bot-token
- https://www.suptask.com/blog/get-slack-token-for-bot-api
