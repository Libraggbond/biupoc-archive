---
title: 'unauth-etherpad: Unauthenticated Etherpad'
cve: ''
severity: 低危
type: ''
vendor: etherpad
product: etherpad
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-etherpad.yaml
biupoc_url: https://poc.biu.life/ti/g0IWKCrKwpZEgwhAnBTauZyVYRsF17zRnbWeTk_UU7Ga5AkUD7oS-nHMohxGJJkdtV_3gvXZe98
references:
- https://groups.google.com/a/groups.cabforum.org/g/infrastructure/c/Abw2n90cvmo
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/bigbluebutton/bigbluebutton/issues/10105
- https://github.com/ether/etherpad
- https://etherpad.org/doc/v1.9.0/
---

# unauth-etherpad: Unauthenticated Etherpad

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g0IWKCrKwpZEgwhAnBTauZyVYRsF17zRnbWeTk_UU7Ga5AkUD7oS-nHMohxGJJkdtV_3gvXZe98) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：etherpad
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Finds Etherpad instances that allow adding new notes without authentication.

## PoC

```yaml
id: unauth-etherpad

info:
  name: Unauthenticated Etherpad
  author: philippedelteil
  severity: low
  description: |
    Finds Etherpad instances that allow adding new notes without authentication.
  classification:
    cpe: cpe:2.3:a:etherpad:etherpad:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: etherpad
    product: etherpad
    shodan-query: http.html:"index.createOpenPad"
  tags: etherpad,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "index.createOpenPad"
          - "index.newPad"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c2fd328e92e8b9304e5ad79727b30ac1ee32c468762473e2423f3c2519e3c28c022100ec4a453eac46003b5e4aad32e7815511622bae2e88662a964b71d0bb07817dbb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-etherpad-unauthenticated-etherpad.yaml`](../../pocs/2025/2025_unauth-etherpad-unauthenticated-etherpad.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-etherpad.yaml
- https://groups.google.com/a/groups.cabforum.org/g/infrastructure/c/Abw2n90cvmo
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/bigbluebutton/bigbluebutton/issues/10105
- https://github.com/ether/etherpad
- https://etherpad.org/doc/v1.9.0/
