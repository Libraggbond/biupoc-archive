---
title: 'sharepoint-sitepages-disclosure: Microsoft SharePoint - Site Pages Disclosure'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Microsoft SharePoint
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-sitepages-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/KzQVSPTyoixUzjZXLMUxCDYh6yd-flJA1YSXzJkFPSCtbJaaYgEbk03j-kbx0qhmBbFnhGFoUrlss1BOuYzAy7jy6AZnrXStXojcEOE3XMIYuCUuIALM
references:
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-sharepoint-site-pages-disclosure_28193
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-27
- https://learn.microsoft.com/en-us/sharepoint/dev/general-development/work-with-site-pages
- https://support.microsoft.com/en-us/office/site-pages-library
---

# sharepoint-sitepages-disclosure: Microsoft SharePoint - Site Pages Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KzQVSPTyoixUzjZXLMUxCDYh6yd-flJA1YSXzJkFPSCtbJaaYgEbk03j-kbx0qhmBbFnhGFoUrlss1BOuYzAy7jy6AZnrXStXojcEOE3XMIYuCUuIALM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Microsoft SharePoint
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Microsoft SharePoint Site Pages library (/SitePages/) is accessible without proper authentication, exposing site content, page structure, and potentially sensitive information. The Site Pages library contains modern SharePoint pages (.aspx files)

## PoC

```yaml
id: sharepoint-sitepages-disclosure

info:
  name: Microsoft SharePoint - Site Pages Disclosure
  author: pussycat0x
  severity: low
  description: |
    Microsoft SharePoint Site Pages library (/SitePages/) is accessible without proper authentication, exposing site content, page structure, and potentially sensitive information. The Site Pages library contains modern SharePoint pages (.aspx files)
  reference:
    - https://learn.microsoft.com/en-us/sharepoint/dev/general-development/work-with-site-pages
    - https://support.microsoft.com/en-us/office/site-pages-library
    - https://learn.microsoft.com/en-us/sharepoint/dev/features/site-pages-overview
  metadata:
    verified: true
    vendor: microsoft
    product: sharepoint
    fofa-query: app="Microsoft-SharePoint"
    shodan-query: cpe:"cpe:2.3:a:microsoft:sharepoint_server"
  tags: sharepoint,microsoft,disclosure,sitepages,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/SitePages/Forms/AllPages.aspx"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Site Contents","Libraries","accessible mode")'
        condition: and
# digest: 4a0a00473045022047b513c4bf2de22b0d8bf0b54031965ff8274c9ffd8e7ee5811ca612ea27c70a022100c36fa52088eaee08a99af0dd99eaf024a6bfcce6db5214ca4acb9625ae6565b3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sharepoint-sitepages-disclosure-microsoft-sharepoint-site-pages-disclosure.yaml`](../../pocs/2025/2025_sharepoint-sitepages-disclosure-microsoft-sharepoint-site-pages-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-sitepages-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-sharepoint-site-pages-disclosure_28193
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-27
- https://learn.microsoft.com/en-us/sharepoint/dev/general-development/work-with-site-pages
- https://support.microsoft.com/en-us/office/site-pages-library
