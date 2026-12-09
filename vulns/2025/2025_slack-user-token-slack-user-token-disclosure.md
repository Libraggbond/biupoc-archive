---
title: 'slack-user-token: Slack User token disclosure'
cve: ''
severity: 高危
type: ''
vendor: slack_archivebot_project
product: slack-user-token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/slack/slack-user-token.yaml
biupoc_url: https://poc.biu.life/ti/Sf_JqiFw-dZfX9dZfvMtXMv7y9CXwWfNI4QoKVHFfWHxoD3HtFX92OumPioLtz8gPhUXyAn9NUwJzGgHsGM
references:
- https://labs.detectify.com/writeups/slack-bot-token-leakage-exposing-business-critical-information/
- https://medium.com/slack-developer-blog/slack-tokens-what-they-are-how-theyre-used-and-how-to-keep-your-data-safe-ed1b00d2715a
- https://www.pindrop.com/article/researchers-find-private-slack-tokens-posted-github/
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/slack_user_token
- https://www.gitguardian.com/remediation/slack-user-token
- https://api.slack.com/authentication/token-types
- https://learn.microsoft.com/en-us/purview/sit-defn-slack-access-token
- https://github.com/rohitcoder/hawk-eye/blob/main/fingerprint.yml
- https://raw.githubusercontent.com/mazen160/secrets-patterns-db/master/datasets/nuclei-regexes.yml
- https://docs.slack.dev/authentication/tokens
---

# slack-user-token: Slack User token disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sf_JqiFw-dZfX9dZfvMtXMv7y9CXwWfNI4QoKVHFfWHxoD3HtFX92OumPioLtz8gPhUXyAn9NUwJzGgHsGM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：slack-user-token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: slack-user-token

info:
  name: Slack User token disclosure
  author: Ice3man,DhiyaneshDK
  severity: high
  reference:
    - https://github.com/praetorian-inc/noseyparker/blob/main/crates/noseyparker/data/default/builtin/rules/slack.yml
    - https://api.slack.com/methods/users.list/test
    - https://api.slack.com/authentication
    - https://github.com/semgrep/semgrep-rules/blob/develop/generic/secrets/gitleaks/slack-user-token.yaml
    - https://github.com/semgrep/semgrep-rules/blob/develop/generic/secrets/gitleaks/slack-user-token.txt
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
          - 'xoxp-[0-9A-Za-z\\-]{74}'
          - '(xox[pe](?:-[0-9]{10,13}){3}-[a-zA-Z0-9-]{28,34})'
        internal: true

  - raw:
      - |
        @Host: https://slack.com:443
        POST /api/users.list?pretty=1 HTTP/1.1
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

    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - contains_all(body, "is_admin", "is_app_user", "is_email_confirmed")
          - contains(content_type, "application/json")
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 490a0046304402202c5ef7062017ae32ff7154a4788807c3a6c34d19a802d7e3ae81bd97b9a9974802201325fc2e11271a261daa29f26725f02b66a89752ce91d072370db9b5e5eebc69:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_slack-user-token-slack-user-token-disclosure.yaml`](../../pocs/2025/2025_slack-user-token-slack-user-token-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/slack/slack-user-token.yaml
- https://labs.detectify.com/writeups/slack-bot-token-leakage-exposing-business-critical-information/
- https://medium.com/slack-developer-blog/slack-tokens-what-they-are-how-theyre-used-and-how-to-keep-your-data-safe-ed1b00d2715a
- https://www.pindrop.com/article/researchers-find-private-slack-tokens-posted-github/
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/slack_user_token
- https://www.gitguardian.com/remediation/slack-user-token
- https://api.slack.com/authentication/token-types
- https://learn.microsoft.com/en-us/purview/sit-defn-slack-access-token
- https://github.com/rohitcoder/hawk-eye/blob/main/fingerprint.yml
- https://raw.githubusercontent.com/mazen160/secrets-patterns-db/master/datasets/nuclei-regexes.yml
- https://docs.slack.dev/authentication/tokens
