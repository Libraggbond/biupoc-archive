---
title: 'browserless-debugger: Exposed Browserless debugger'
cve: ''
severity: 中危
type: ''
vendor: browserless
product: browserless-debugger
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/browserless-debugger.yaml
biupoc_url: https://poc.biu.life/ti/L-6IObtYhj1Z5ukB8eBSdAlt4hIC-QHP8dj7iBFuIBg2jJd63q1wLhZuK-9WNOULb64wKCKoXCM0rXA
references:
- https://github.com/browserless/debugger
- https://s4e.io/tools/exposed-browserless-debugger-detection-scanner
- https://docs.browserless.io/enterprise/live-debugger
- https://docs.browserless.io/baas/interactive-browser-sessions/live-debugger
- https://www.browserless.io/blog/live-debugger
- https://www.browserless.io/blog/new-live-debugger
- https://hub.docker.com/r/browserless/chrome
- https://chrome.browserless.io/
- https://docs.browserless.io/
- https://github.com/browserless/browserless
---

# browserless-debugger: Exposed Browserless debugger

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L-6IObtYhj1Z5ukB8eBSdAlt4hIC-QHP8dj7iBFuIBg2jJd63q1wLhZuK-9WNOULb64wKCKoXCM0rXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：browserless-debugger
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Browserless instance can be used to make web requests. May worth checking /workspace for juicy files.

## PoC

```yaml
id: browserless-debugger

info:
  name: Exposed Browserless debugger
  author: ggranjus
  severity: medium
  description: Browserless instance can be used to make web requests. May worth checking /workspace for juicy files.
  reference:
    - https://docs.browserless.io/docs/docker.html#securing-your-instance
  classification:
    cpe: cpe:2.3:a:browserless:chrome:*:*:*:*:node.js:*:*:*
  metadata:
    max-request: 1
    vendor: browserless
    product: chrome
    shodan-query: http.title:"browserless debugger"
  tags: browserless,unauth,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>browserless debugger</title>"
          - "<code>Click the ► button to run your code.</code>"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a004730450220355ea6546f125195121a6d12bf275f86a3afc5dfbb50cbd506ed4b2d5e309e720221008e501da5d1d6a7c994ade9beca024cc3dc52e34a3b57f9b8f4f093fbe2033160:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_browserless-debugger-exposed-browserless-debugger.yaml`](../../pocs/2025/2025_browserless-debugger-exposed-browserless-debugger.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/browserless-debugger.yaml
- https://github.com/browserless/debugger
- https://s4e.io/tools/exposed-browserless-debugger-detection-scanner
- https://docs.browserless.io/enterprise/live-debugger
- https://docs.browserless.io/baas/interactive-browser-sessions/live-debugger
- https://www.browserless.io/blog/live-debugger
- https://www.browserless.io/blog/new-live-debugger
- https://hub.docker.com/r/browserless/chrome
- https://chrome.browserless.io/
- https://docs.browserless.io/
- https://github.com/browserless/browserless
