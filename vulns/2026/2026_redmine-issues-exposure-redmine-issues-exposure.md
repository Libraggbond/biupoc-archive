---
title: 'redmine-issues-exposure: Redmine Issues - Exposure'
cve: ''
severity: 中危
type: ''
vendor: redmine
product: Redmine
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/redmine-issues-exposure.yaml
biupoc_url: https://poc.biu.life/ti/t-k47tbRH79cQSFf6mNGtDJsHlHh3ZQO8a5txMyUtrFrqMuROuo266gidGsNZtpL1sLVMdWo4VcgkAwv1g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/redmine-issues-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/redmine-issues-exposure_28705
- https://www.redmine.org/projects/redmine/wiki/rest_api
---

# redmine-issues-exposure: Redmine Issues - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t-k47tbRH79cQSFf6mNGtDJsHlHh3ZQO8a5txMyUtrFrqMuROuo266gidGsNZtpL1sLVMdWo4VcgkAwv1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Redmine
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Redmine instance exposed issues via the REST API without authentication. This could have leaked sensitive project information, issue details, and user data.

## PoC

```yaml
id: redmine-issues-exposure

info:
  name: Redmine Issues - Exposure
  author: theamanrawat
  severity: medium
  description: |
    Redmine instance exposed issues via the REST API without authentication. This could have leaked sensitive project information, issue details, and user data.
  reference:
    - https://www.redmine.org/projects/redmine/wiki/rest_api
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 2
    shodan-query: http.title:"Redmine"
    fofa-query: app="Redmine"
  tags: misconfig,redmine,exposure,disclosure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/issues.json"
      - "{{BaseURL}}/issues.json?limit=25"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"issues":'
          - '"total_count":'
          - '"project":'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206f18e4d3ddd4a7faa9a9816db7fc437a46e1744213366da78f6326ce86ec6310022100b0f637965039f103a5780b0f2e8aa93ae9ee61811b0a2de8bce44d4f5179e3c3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_redmine-issues-exposure-redmine-issues-exposure.yaml`](../../pocs/2026/2026_redmine-issues-exposure-redmine-issues-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/redmine-issues-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/redmine-issues-exposure_28705
- https://www.redmine.org/projects/redmine/wiki/rest_api
