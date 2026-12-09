---
title: 'meteor-takeover: Meteor subdomain takeover'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Meteor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/meteor-takeover.yaml
biupoc_url: https://poc.biu.life/ti/G3vmJ9d7ng3riiY4SeeUIO7EJbLVr_TQp_jcYJSfdnd3p2HTOkgV9v9it30jMSpcdwUlozNRHWE
references:
- https://infosecwriteups.com/meteor-subdomain-takeover-b33034a44aa7
- https://rivalsec.github.io/blog/2022/12/02/meteor.html
- https://s4e.io/tools/meteor-takeover-detection-scanner
- https://github.com/Stratus-Security/Subdominator
- https://subdosec.vulnshot.com/result/pub/meteor.com/2024-09-09
- https://app.daily.dev/posts/meteor-subdomain-takeover-4cgipku3f
---

# meteor-takeover: Meteor subdomain takeover

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G3vmJ9d7ng3riiY4SeeUIO7EJbLVr_TQp_jcYJSfdnd3p2HTOkgV9v9it30jMSpcdwUlozNRHWE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Meteor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Meteor takeover was detected.

## PoC

```yaml
id: meteor-takeover

info:
  name: Meteor subdomain takeover
  author: rivalsec
  severity: high
  description: Meteor takeover was detected.
  reference:
    - https://rivalsec.github.io/blog/2022/12/02/meteor.html
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/321
  metadata:
    max-request: 1
  tags: takeover,meteor,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: word
        words:
          - "404 Not Found: No applications registered for host '"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100efaeab05bb4dc67657b6ec08f9a142168497b88d20ac0c42311fd0fcca0e55cc022100e6da64f61a2c72b03b9b95dc0ce43711a3d92c2f474e7efd600659bb259997e1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_meteor-takeover-meteor-subdomain-takeover.yaml`](../../pocs/2025/2025_meteor-takeover-meteor-subdomain-takeover.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/meteor-takeover.yaml
- https://infosecwriteups.com/meteor-subdomain-takeover-b33034a44aa7
- https://rivalsec.github.io/blog/2022/12/02/meteor.html
- https://s4e.io/tools/meteor-takeover-detection-scanner
- https://github.com/Stratus-Security/Subdominator
- https://subdosec.vulnshot.com/result/pub/meteor.com/2024-09-09
- https://app.daily.dev/posts/meteor-subdomain-takeover-4cgipku3f
