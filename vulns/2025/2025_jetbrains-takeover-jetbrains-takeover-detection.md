---
title: 'jetbrains-takeover: Jetbrains Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: jetbrains
product: Jetbrains
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/jetbrains-takeover.yaml
biupoc_url: https://poc.biu.life/ti/IsQLE5lZXGMZzmwzRo6E9vYoj01qG9ev0VvABkNa4PIYrBuWLRwGKjbiZpBCcXWQcZoVZcPwJumy2yFo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/jetbrains-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=2e847841080be609b5ad7d907bf2910ee06af1fe+69
- https://thehackernews.com/2024/02/critical-jetbrains-teamcity-on-premises.html
- https://www.jetbrains.com/privacy-security/issues-fixed/
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://socprime.com/blog/cve-2024-27198-and-cve-2024-27199-detection-critical-vulnerabilities-in-jetbrains-teamcity-pose-escalating-risks-with-exploits-underway/
---

# jetbrains-takeover: Jetbrains Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IsQLE5lZXGMZzmwzRo6E9vYoj01qG9ev0VvABkNa4PIYrBuWLRwGKjbiZpBCcXWQcZoVZcPwJumy2yFo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jetbrains
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jetbrains takeover was detected.

## PoC

```yaml
id: jetbrains-takeover

info:
  name: Jetbrains Takeover Detection
  author: pdteam
  severity: high
  description: Jetbrains takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/pull/107
  metadata:
    max-request: 1
  tags: takeover,jetbrains,vuln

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
          - is not a registered InCloud YouTrack.

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a00463044022026304b014e8073fdc7fbda754c891346394029974b24d72efb5d9966a1b01273022053291a8af21d3e6765966ae248d321dde903544ffc6e163709965ba7c5ab79f9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jetbrains-takeover-jetbrains-takeover-detection.yaml`](../../pocs/2025/2025_jetbrains-takeover-jetbrains-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/jetbrains-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=2e847841080be609b5ad7d907bf2910ee06af1fe+69
- https://thehackernews.com/2024/02/critical-jetbrains-teamcity-on-premises.html
- https://www.jetbrains.com/privacy-security/issues-fixed/
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://socprime.com/blog/cve-2024-27198-and-cve-2024-27199-detection-critical-vulnerabilities-in-jetbrains-teamcity-pose-escalating-risks-with-exploits-underway/
