---
title: 'kodbox-installer: Kodbox Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: kodcloud
product: kodbox-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/kodbox-installer.yaml
biupoc_url: https://poc.biu.life/ti/rn-6MGRUg40wYqth9fTmMnHADzLwRz1cQQ2LMe9JiO1_PDBKcSdAQhJw5EkpXKOGrN2ZAPxUyCpl7dXUVT-891JHEXs2
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/kodbox-installer.yaml
- https://s4e.io/tools/kodbox-installation-page-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/kalcaddle/kodbox
- https://docs.kodcloud.com/
- https://hub.docker.com/r/kodcloud/kodbox
- https://support.websoft9.com/en/docs/kodbox
- https://www.appbox.co/apps/Kodbox
---

# kodbox-installer: Kodbox Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rn-6MGRUg40wYqth9fTmMnHADzLwRz1cQQ2LMe9JiO1_PDBKcSdAQhJw5EkpXKOGrN2ZAPxUyCpl7dXUVT-891JHEXs2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：kodbox-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kodbox is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: kodbox-installer

info:
  name: Kodbox Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Kodbox is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:kodcloud:kodbox:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: kodcloud
    product: kodbox
    fofa-query: title="kodbox" && body="install"
  tags: misconfig,exposure,install,kodbox,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Kodbox-Installation"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100cf648c12974b549212c17bbed74a248ab52358abf2085ae647d28c57288e5f4402207c6781a6b780738bf4107a45b1bbf638a1e6829dc82e61269e0f7f0139283ebc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kodbox-installer-kodbox-installation-page-exposure.yaml`](../../pocs/2025/2025_kodbox-installer-kodbox-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/kodbox-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/kodbox-installer.yaml
- https://s4e.io/tools/kodbox-installation-page-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/kalcaddle/kodbox
- https://docs.kodcloud.com/
- https://hub.docker.com/r/kodcloud/kodbox
- https://support.websoft9.com/en/docs/kodbox
- https://www.appbox.co/apps/Kodbox
