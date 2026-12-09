---
title: 'sharepoint-layouts-disclosure: Microsoft SharePoint - Layouts Disclosure'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Microsoft SharePoint
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-layouts-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/ccUloJi5xiLFwhFPoXIizqRv2wjX1IfIm9JyuBUCb2fyjZHswYKkBfPpkB_jpEZe9rA73gJGldujWt0RCul0VTBcjPgL1NUenIXuqcdtbXsT
references:
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
- https://cve.imfht.com/poc_detail/ec8b20d2822e1315604d9583349353c9052496b2
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-25
---

# sharepoint-layouts-disclosure: Microsoft SharePoint - Layouts Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ccUloJi5xiLFwhFPoXIizqRv2wjX1IfIm9JyuBUCb2fyjZHswYKkBfPpkB_jpEZe9rA73gJGldujWt0RCul0VTBcjPgL1NUenIXuqcdtbXsT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Microsoft SharePoint
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Detected exposed SharePoint Layouts endpoints.

## PoC

```yaml
id: sharepoint-layouts-disclosure

info:
  name: Microsoft SharePoint - Layouts Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Detected exposed SharePoint Layouts endpoints.
  reference:
    - https://sharepointstuff.com/2021/03/30/useful-sharepoint-urls/
  metadata:
    max-request: 2
    verified: true
    shodan-query: http.title:"SharePoint"
    fofa-query: title="SharePoint"
  tags: sharepoint,microsoft,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_layouts/15/viewlsts.aspx"
      - "{{BaseURL}}/_layouts/viewlsts.aspx"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Site Contents","Libraries") || contains_all(body, "All Site Content","accessible mode")'
        condition: and
# digest: 4a0a00473045022100b59ac671dbdfa590e9d0781cedf0d5e5f9109b3f1ff5cb6d86d43cad46a47f4602206edb6274143f232a85e30cceeedc0aafb85be02d5621738392bac20635e8f53c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sharepoint-layouts-disclosure-microsoft-sharepoint-layouts-disclosure.yaml`](../../pocs/2025/2025_sharepoint-layouts-disclosure-microsoft-sharepoint-layouts-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-layouts-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
- https://cve.imfht.com/poc_detail/ec8b20d2822e1315604d9583349353c9052496b2
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-25
