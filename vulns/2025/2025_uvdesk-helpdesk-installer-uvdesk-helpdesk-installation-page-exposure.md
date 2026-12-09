---
title: 'uvdesk-helpdesk-installer: UVDesk Helpdesk Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: UVDesk Helpdesk Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/uvdesk-helpdesk-installer.yaml
biupoc_url: https://poc.biu.life/ti/oqIPS6yiA3xcKuY3GstK8aoxHIsqOfo5UvI6coJDNpvn-d7jAiElgGpXJZq73z4vZA7d-eTig5SCAdVYQmxVGg3yyAYGT3Ax9S55OwFJ-JJS
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/uvdesk-helpdesk-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
---

# uvdesk-helpdesk-installer: UVDesk Helpdesk Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oqIPS6yiA3xcKuY3GstK8aoxHIsqOfo5UvI6coJDNpvn-d7jAiElgGpXJZq73z4vZA7d-eTig5SCAdVYQmxVGg3yyAYGT3Ax9S55OwFJ-JJS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：UVDesk Helpdesk Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed UVDesk Helpdesk Installation page.

## PoC

```yaml
id: uvdesk-helpdesk-installer

info:
  name: UVDesk Helpdesk Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed UVDesk Helpdesk Installation page.
  reference:
    - https://www.uvdesk.com/en/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"UVDesk Helpdesk Community Edition - Installation Wizard"
  tags: misconfig,install,exposure,uvdesk,helpdesk,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/#welcome"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "UVDesk Helpdesk Community Edition - Installation Wizard"

      - type: status
        status:
          - 200
# digest: 490a004630440220361168f9a130c732c74fa905011b727957f5ce1d705e4658a52abc09db121fe30220021974c962990ba2710858385d580b086bf2ba5675c0051bba4f4a4504c4db97:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_uvdesk-helpdesk-installer-uvdesk-helpdesk-installation-page-exposure.yaml`](../../pocs/2025/2025_uvdesk-helpdesk-installer-uvdesk-helpdesk-installation-page-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/uvdesk-helpdesk-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
