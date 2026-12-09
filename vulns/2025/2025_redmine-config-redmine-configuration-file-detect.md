---
title: 'redmine-config: Redmine Configuration File - Detect'
cve: ''
severity: 高危
type: ''
vendor: redmine
product: Redmine
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/redmine-config.yaml
biupoc_url: https://poc.biu.life/ti/GwS8NDZYgeuiIddyo4DDd72b9Bc8rwZ-xry4Pb2lrM9Pm25FPsTQxsk8rVABIzj3A1uTEoU8TEOyHB0S8DGHI4Rexw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/redmine-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/redmine-settings.yaml
---

# redmine-config: Redmine Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GwS8NDZYgeuiIddyo4DDd72b9Bc8rwZ-xry4Pb2lrM9Pm25FPsTQxsk8rVABIzj3A1uTEoU8TEOyHB0S8DGHI4Rexw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Redmine
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Redmine configuration file was detected.

## PoC

```yaml
id: redmine-config

info:
  name: Redmine Configuration File - Detect
  author: DhiyaneshDK
  severity: high
  description: Redmine configuration file was detected.
  reference:
    - https://www.exploit-db.com/ghdb/5803
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
    cpe: cpe:2.3:a:redmine:redmine:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 3
    google-query: intitle:"index of" configuration.yml
    product: redmine
    vendor: redmine
  tags: exposure,redmine,devops,edb,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/configuration.yml"
      - "{{BaseURL}}/config/configuration.yml"
      - "{{BaseURL}}/redmine/config/configuration.yml"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "user_name"
          - "password"
          - "Redmine"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "text/html"
        negative: true
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022005cb7b6913cf6f342f5c52d599f38b5d53a5108e82ea0dd26b8ef63b504647ad0220301e83640272137e0301bbf855a85a878a3da0fd2de4f605d3ddcdbd63e412be:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_redmine-config-redmine-configuration-file-detect.yaml`](../../pocs/2025/2025_redmine-config-redmine-configuration-file-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/redmine-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/redmine-settings.yaml
