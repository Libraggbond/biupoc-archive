---
title: 'chatgpt-web-unauth: ChatGPT Web - Unauthorized Access'
cve: ''
severity: 高危
type: ''
vendor: chanzhaoyu
product: ChatGPT Web
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/chatgpt-web-unauth.yaml
biupoc_url: https://poc.biu.life/ti/OfRSGG2Rb2P5ZYhF-sj0zdwZMQke9jhsARH9v0xcnc_7c-bMdtgP6i4WBXNsXRGpPBpWHbv_xq2m7mUfKfVa4ALduXhNNQ4m
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/7969
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/chatgpt-web-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.2
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
---

# chatgpt-web-unauth: ChatGPT Web - Unauthorized Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OfRSGG2Rb2P5ZYhF-sj0zdwZMQke9jhsARH9v0xcnc_7c-bMdtgP6i4WBXNsXRGpPBpWHbv_xq2m7mUfKfVa4ALduXhNNQ4m) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ChatGPT Web
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ChatGPT Web is exposed.

## PoC

```yaml
id: chatgpt-web-unauth

info:
  name: ChatGPT Web - Unauthorized Access
  author: SleepingBag945
  severity: high
  description: ChatGPT Web is exposed.
  classification:
    cpe: cpe:2.3:a:chanzhaoyu:chatgpt_web:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: chanzhaoyu
    product: chatgpt_web
    fofa-query: app="Chatgpt-web"
  tags: chatgpt,unauth,misconfig,vuln,ai

http:
  - raw:
      - |
        POST /api/session HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json

        {}

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"status":"Success"'
          - '"auth":false'
          - 'ChatGPTAPI'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f8fc36516b3360bb65492c544d73759757d923e0a7470afb090c6a21e2b703e1022100ce8f69f90e70cc66efa1075ae1a3e99950e449b25558a2bd7834d19d571fcca7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_chatgpt-web-unauth-chatgpt-web-unauthorized-access.yaml`](../../pocs/2025/2025_chatgpt-web-unauth-chatgpt-web-unauthorized-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/issues/7969
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/chatgpt-web-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.2
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
