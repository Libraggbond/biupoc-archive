---
title: 'glpi-directory-listing: GLPI - Directory Listing and Session Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: glpi-directory-listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/glpi-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/iIabtCk1PnbrFcCSHKk2S8K7y_vI8hzAQMjmprTzytncDe8_q0KNzOqWm_CEdGfNjhcT_eZVi7EZFYjpJeGD4XHyQg7hsLXA5ikbu2s4qmzcnA
references:
- https://pentest-tools.com/vulnerabilities-exploits/glpi-directory-listing-and-session-exposure_28591
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/glpi-directory-listing.yaml
- https://s4e.io/tools/glpi-directory-listing-vulnerability-scanner
- https://sensepost.com/blog/2025/leakymetry-circumventing-glpi-authentication/
- https://github.com/projectdiscovery/nuclei-templates/issues/3138
---

# glpi-directory-listing: GLPI - Directory Listing and Session Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iIabtCk1PnbrFcCSHKk2S8K7y_vI8hzAQMjmprTzytncDe8_q0KNzOqWm_CEdGfNjhcT_eZVi7EZFYjpJeGD4XHyQg7hsLXA5ikbu2s4qmzcnA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：glpi-directory-listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detected GLPI directory listing exposed sensitive files and PHP session data, potentially allowing session hijacking or information disclosure.

## PoC

```yaml
id: glpi-directory-listing

info:
  name: GLPI - Directory Listing and Session Exposure
  author: RedTeamBrasil,ImNightmaree,0x_Akoko
  severity: medium
  description: |
    Detected GLPI directory listing exposed sensitive files and PHP session data, potentially allowing session hijacking or information disclosure.
  reference:
    - https://glpi-project.org/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-548
  metadata:
    verified: true
    max-request: 4
    shodan-query: http.title:"Index of" http.html:"glpi"
    fofa-query: body="Index of" && body="glpi"
  tags: glpi,misconfig,exposure,session,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/glpi/files/"
      - "{{BaseURL}}/glpi/files/_sessions/"
      - "{{BaseURL}}/files/_sessions/"
      - "{{BaseURL}}/glpi/"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Index of", "Parent Directory")'
          - 'contains_any(body, "glpi", "sess_", "_sessions", "_cron", "_dumps")'
        condition: and
# digest: 4a0a00473045022100b172c4de1f1e927071f6cbd999ce2ad5894b859a611e3b146c7d12d38900b46e0220332feec75a8ac9fcd171a191eb3113b5f7022c680e7aeba93fcc71e102d63b3e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_glpi-directory-listing-glpi-directory-listing-and-session-exposure.yaml`](../../pocs/2025/2025_glpi-directory-listing-glpi-directory-listing-and-session-exposure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/glpi-directory-listing-and-session-exposure_28591
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/glpi-directory-listing.yaml
- https://s4e.io/tools/glpi-directory-listing-vulnerability-scanner
- https://sensepost.com/blog/2025/leakymetry-circumventing-glpi-authentication/
- https://github.com/projectdiscovery/nuclei-templates/issues/3138
