---
title: 'vironeer-installer: Vironeer Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: vironeer-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/vironeer-installer.yaml
biupoc_url: https://poc.biu.life/ti/N5g6Ml6lKgL9k5jd-Urt2TumBTUjNQ61lvlc7_b1Q07PsfqxwTv_EAf9V6jS-jqQ3462sin483RaXdJMPQ
references:
- https://s4e.io/tools/vironeer-installer-web-installer-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/vironeer-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://ar.opinato.io/vironeer/installer/
- https://codecanyon.net/user/vironeer/portfolio
---

# vironeer-installer: Vironeer Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N5g6Ml6lKgL9k5jd-Urt2TumBTUjNQ61lvlc7_b1Q07PsfqxwTv_EAf9V6jS-jqQ3462sin483RaXdJMPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：vironeer-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Vironeer is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: vironeer-installer

info:
  name: Vironeer Installer - Exposure
  author: DhiyaneshDk
  severity: high
  description: Vironeer is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    fofa-query: icon_hash="1315386913"
  tags: misconfig,vironeer,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/information/database'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Vironeer Installer'

      - type: status
        status:
          - 200
# digest: 490a0046304402206dcc3cde2909df826e55bbe52c712d0885b3809017e2c97d3c9f9bc47c57137702204749ccf5fe60fca85cc44f4dba6631653be73ab4f98aaae95cdab4381083b39e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vironeer-installer-vironeer-installer-exposure.yaml`](../../pocs/2025/2025_vironeer-installer-vironeer-installer-exposure.yaml)


## 参考链接

- https://s4e.io/tools/vironeer-installer-web-installer-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/vironeer-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://ar.opinato.io/vironeer/installer/
- https://codecanyon.net/user/vironeer/portfolio
