---
title: 'sharepoint-lists-api-disclosure: Microsoft SharePoint - List API Disclosure'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Microsoft SharePoint
published: '2025-12-12'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/microsoft/sharepoint-lists-api-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/x0ru7Y_iJYjKBwKw5ZEF2PojOjfRG4-2FnVYMvw7TaTHLZub0gCrHZAV8c9HN_ciQ5taElLsWqj_DKBrQDi1vFoYHrEGhHrcZJ7lx3652MUj9qk-43lT
references:
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-sharepoint-list-api-disclosure_28255
- https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/working-with-lists-and-list-items-with-rest
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.5
- https://cve.imfht.com/poc_detail/533e405b139927221c521343ceb17b008a5493e8
- https://t3rry1ng.com/blog/nuclei-poc-2025-12-04
---

# sharepoint-lists-api-disclosure: Microsoft SharePoint - List API Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x0ru7Y_iJYjKBwKw5ZEF2PojOjfRG4-2FnVYMvw7TaTHLZub0gCrHZAV8c9HN_ciQ5taElLsWqj_DKBrQDi1vFoYHrEGhHrcZJ7lx3652MUj9qk-43lT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Microsoft SharePoint
- **收录日期**：2025-12-12
- **PoC 状态**：Public

## 描述

Detected exposed SharePoint lists-api endpoint without proper authentication, exposing site content and metadata.

## PoC

```yaml
id: sharepoint-lists-api-disclosure

info:
  name: Microsoft SharePoint - List API Disclosure
  author: theamanrawat
  severity: low
  description: |
    Detected exposed SharePoint lists-api endpoint without proper authentication, exposing site content and metadata.
  reference:
    - https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/working-with-lists-and-list-items-with-rest
  metadata:
    verified: true
    max-request: 1
    vendor: microsoft
    product: sharepoint
    shodan-query: http.title:"SharePoint"
    fofa-query: title="SharePoint"
  tags: sharepoint,microsoft,exposure,misconfig,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/_api/web/lists"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "TemplateFeatureId","d:ParentWebUrl", "Web/Lists")'
        condition: and
# digest: 4b0a00483046022100a7539a5a290ced65b9b6fcf9d4896f4f4a7823b9fa66ad09b2bc82aa498e6e51022100af6020fc7e622be5556d8919f9d5cf89cce2b698e259f768c50c0c2b5a63382e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sharepoint-lists-api-disclosure-microsoft-sharepoint-list-api-disclosure.yaml`](../../pocs/2025/2025_sharepoint-lists-api-disclosure-microsoft-sharepoint-list-api-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/microsoft/sharepoint-lists-api-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-sharepoint-list-api-disclosure_28255
- https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/working-with-lists-and-list-items-with-rest
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.5
- https://cve.imfht.com/poc_detail/533e405b139927221c521343ceb17b008a5493e8
- https://t3rry1ng.com/blog/nuclei-poc-2025-12-04
