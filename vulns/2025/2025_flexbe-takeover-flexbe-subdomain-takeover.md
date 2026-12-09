---
title: 'flexbe-takeover: Flexbe Subdomain Takeover'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Flexbe
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/flexbe-takeover.yaml
biupoc_url: https://poc.biu.life/ti/sAmtjIyXABZEHF_693YCG-Ay35m1RQMrwvydKKWDI-SFdw6NGUwfe9fnsjZ0hGsEqPa1-9J4LNsH
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/takeovers/flexbe-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/flexbe-takeover.yaml
- https://github.com/Akokonunes/Private-Nuclei-Templates/blob/main/takeovers/flexbe-takeover.yaml
- https://github.com/Stratus-Security/Subdominator
- https://help.flexbe.com/subdomains/
---

# flexbe-takeover: Flexbe Subdomain Takeover

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sAmtjIyXABZEHF_693YCG-Ay35m1RQMrwvydKKWDI-SFdw6NGUwfe9fnsjZ0hGsEqPa1-9J4LNsH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Flexbe
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Flexbe takeover was detected.

## PoC

```yaml
id: flexbe-takeover

info:
  name: Flexbe Subdomain Takeover
  author: 0x_Akoko
  severity: high
  description: Flexbe takeover was detected.
  reference:
    - https://web.archive.org/web/20211002185648/https://github.com/EdOverflow/can-i-take-over-xyz/issues/237
    - https://help.flexbe.com/domains/
  metadata:
    max-request: 1
  tags: takeover,flexbe,vuln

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
        condition: and
        words:
          - "Domain not configured"
          - "flexbe.com"

      - type: status
        status:
          - 404

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a004630440220089d348b730469be1852e3e0b8ce2c16098bfe9efd35f03b76b20d51c202903102207a205d00b303dc13ad17de16e0208046eb2f4a338a488b3cccfbd0481a55f943:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_flexbe-takeover-flexbe-subdomain-takeover.yaml`](../../pocs/2025/2025_flexbe-takeover-flexbe-subdomain-takeover.yaml)


## 参考链接

- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/takeovers/flexbe-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/flexbe-takeover.yaml
- https://github.com/Akokonunes/Private-Nuclei-Templates/blob/main/takeovers/flexbe-takeover.yaml
- https://github.com/Stratus-Security/Subdominator
- https://help.flexbe.com/subdomains/
