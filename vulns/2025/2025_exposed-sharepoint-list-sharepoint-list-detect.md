---
title: 'exposed-sharepoint-list: Sharepoint List - Detect'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Sharepoint List
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-sharepoint-list.yaml
biupoc_url: https://poc.biu.life/ti/HM22gEa4-aeObZGlZPvZDVVHJGwYGw6OoqTh6EWSI5IifVoO4hFQYiGsyCyjwt41KOetrWvbSvCDATo8oeP75g
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/exposed-sharepoint-list.yaml
- https://github.com/Elsfa7-110/mynuclei-templates/blob/main/exposed-sharepoint-list.yaml
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-sharepoint-list-api-disclosure_28255
- https://hackerone.com/reports/761158
- https://hackerone.com/reports/300539
- https://www.acunetix.com/vulnerabilities/web/sharepoint-exposed-web-services/
- https://soltanali0.medium.com/unauthenticated-sharepoint-file-enumeration-and-downloading-a39ecc07e688
- https://www.tenable.com/plugins/was/114148
---

# exposed-sharepoint-list: Sharepoint List - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HM22gEa4-aeObZGlZPvZDVVHJGwYGw6OoqTh6EWSI5IifVoO4hFQYiGsyCyjwt41KOetrWvbSvCDATo8oeP75g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Sharepoint List
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sharepoint list was detected because of improper configuration. An anonymous user can access SharePoint Web Services.

## PoC

```yaml
id: exposed-sharepoint-list

info:
  name: Sharepoint List - Detect
  author: ELSFA7110
  severity: medium
  description: Sharepoint list was detected because of improper configuration. An anonymous user can access SharePoint Web Services.
  reference:
    - https://hackerone.com/reports/761158
    - https://hackerone.com/reports/300539
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: hackerone,config,exposure,sharepoint,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_vti_bin/lists.asmx?WSDL"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "GetListResponse"
          - "GetList"
        part: body
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ae7108e1376a75c88cf16d6aecd7a1fb581e5920be65cd05742b5999272bd2740221009e9692e3082ba381fae9636405cbddbf795541f44316fef88f55fc0743a2cf11:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-sharepoint-list-sharepoint-list-detect.yaml`](../../pocs/2025/2025_exposed-sharepoint-list-sharepoint-list-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-sharepoint-list.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/exposed-sharepoint-list.yaml
- https://github.com/Elsfa7-110/mynuclei-templates/blob/main/exposed-sharepoint-list.yaml
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-sharepoint-list-api-disclosure_28255
- https://hackerone.com/reports/761158
- https://hackerone.com/reports/300539
- https://www.acunetix.com/vulnerabilities/web/sharepoint-exposed-web-services/
- https://soltanali0.medium.com/unauthenticated-sharepoint-file-enumeration-and-downloading-a39ecc07e688
- https://www.tenable.com/plugins/was/114148
