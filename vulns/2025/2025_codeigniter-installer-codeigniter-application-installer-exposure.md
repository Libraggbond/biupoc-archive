---
title: 'codeigniter-installer: Codeigniter Application Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: codeigniter
product: Codeigniter
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/codeigniter-installer.yaml
biupoc_url: https://poc.biu.life/ti/KorL5XxqoqEhGfi6lbGoju67mspWGyps5awVA1g0gWS8E39mIlawxA3jKdOJrM8UDcuFZi8vFDU3sZSiQ_C9x2dRq7v4AWS7TH72
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/codeigniter-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://github.com/projectdiscovery/nuclei-templates
---

# codeigniter-installer: Codeigniter Application Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KorL5XxqoqEhGfi6lbGoju67mspWGyps5awVA1g0gWS8E39mIlawxA3jKdOJrM8UDcuFZi8vFDU3sZSiQ_C9x2dRq7v4AWS7TH72) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Codeigniter
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Codeigniter Application is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: codeigniter-installer

info:
  name: Codeigniter Application Installer Exposure
  author: ritikchaddha
  severity: high
  description: Codeigniter Application is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:codeigniter:codeigniter:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: codeigniter
    product: codeigniter
    shodan-query: http.title:"Codeigniter Application Installer"
  tags: misconfig,codeigniter,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Codeigniter Application Installer'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100853e2e50f90cc02979c8c5ec348d0d23c9b061988d1baa493748930a069a57a802210085d28f6d08b54a6877fecfd09239b3206ac118041770bbd9abd49dc03d3b71f0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_codeigniter-installer-codeigniter-application-installer-exposure.yaml`](../../pocs/2025/2025_codeigniter-installer-codeigniter-application-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/codeigniter-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://github.com/projectdiscovery/nuclei-templates
