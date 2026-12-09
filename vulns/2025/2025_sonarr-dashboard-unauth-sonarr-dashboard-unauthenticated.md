---
title: 'sonarr-dashboard-unauth: Sonarr Dashboard - Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: sonarr
product: Sonarr
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sonarr-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/-bU4YkumwBo8rYgyHDswzcz0XmfmaHCSyHXxN8F9N5-nBJtObH7L0ogTOxkvMiEGnsIpd8GVlLp8Pm3Jvk5oG3z9byr62w
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sonarr-dashboard-unauth.yaml
---

# sonarr-dashboard-unauth: Sonarr Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-bU4YkumwBo8rYgyHDswzcz0XmfmaHCSyHXxN8F9N5-nBJtObH7L0ogTOxkvMiEGnsIpd8GVlLp8Pm3Jvk5oG3z9byr62w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Sonarr
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposure of Sonarr dashboard which can lead to sensitive information disclosure.

## PoC

```yaml
id: sonarr-dashboard-unauth

info:
  name: Sonarr Dashboard - Unauthenticated
  author: ProjectDiscoveryAI
  severity: medium
  description: |
    Exposure of Sonarr dashboard which can lead to sensitive information disclosure.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"sonarr"
  tags: sonarr,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Sonarr</title>"

      - type: word
        part: body
        words:
          - "Login - Sonarr"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e712674ed5f1c71e3f3d23e248ab5be8809421ee2590433467a7aa4c2f670ae402204a9cd42ac0c737c277eb9d2e5d74e3d846b5b4517fa1ed0a64fffa580b8a14cd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sonarr-dashboard-unauth-sonarr-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_sonarr-dashboard-unauth-sonarr-dashboard-unauthenticated.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sonarr-dashboard-unauth.yaml
