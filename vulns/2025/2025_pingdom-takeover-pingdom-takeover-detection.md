---
title: 'pingdom-takeover: Pingdom Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Pingdom
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/pingdom-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Sbt6PKj1lZVwwQu0ON6YEWoXHBCVKtiKv9N2dFRdluo-oSzdK2ckwB0ex0v64gDV27lhFx6Jr-l5Wg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/pingdom-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/144
- https://github.com/ping-0day/templates/blob/main/pingdom-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://labs.detectify.com/writeups/hostile-subdomain-takeover-using-heroku-github-desk-more/
- https://www.tenable.com/plugins/was/114146
- https://github.com/mikaww1/Subdomain-Checker
- https://github.com/Stratus-Security/Subdominator
- https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html
- https://projectdiscovery.io/blog/guide-to-dns-takeovers
---

# pingdom-takeover: Pingdom Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sbt6PKj1lZVwwQu0ON6YEWoXHBCVKtiKv9N2dFRdluo-oSzdK2ckwB0ex0v64gDV27lhFx6Jr-l5Wg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Pingdom
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pingdom takeover was detected.

## PoC

```yaml
id: pingdom-takeover

info:
  name: Pingdom Takeover Detection
  author: pdteam
  severity: high
  description: Pingdom takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/144
  metadata:
    max-request: 1
  tags: takeover,pingdom,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - Public Report Not Activated
          - This public report page has not been activated by the user

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a004730450220379cc3e162eaebaf71dcfc62841319aeb42037fa91db4b89bcaa2caeb5af56f40221008e48f38b2360bf3a03e238bcc738419adcab0d79aa04acd1958f6e6a4b661124:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pingdom-takeover-pingdom-takeover-detection.yaml`](../../pocs/2025/2025_pingdom-takeover-pingdom-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/pingdom-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/pingdom-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/144
- https://github.com/ping-0day/templates/blob/main/pingdom-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://labs.detectify.com/writeups/hostile-subdomain-takeover-using-heroku-github-desk-more/
- https://www.tenable.com/plugins/was/114146
- https://github.com/mikaww1/Subdomain-Checker
- https://github.com/Stratus-Security/Subdominator
- https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html
- https://projectdiscovery.io/blog/guide-to-dns-takeovers
