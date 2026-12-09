---
title: 'sharepoint-masterpage-disclosure: Microsoft SharePoint - Master Page Disclosure'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Microsoft SharePoint
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-masterpage-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/pjtRT_hP32sEQiLfsb3G983JLjKAqU9u5vl3fFI4PFOXohTOSDv0J04kMBVeIlOwek9Uw-rVeN0PQtTVUxfVE32GI_s_7AHqK71H58WMNJ5njcgJx0D0zQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-masterpage-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://cve.imfht.com/poc_detail/a4bdf430b856d1043df8f346ed499578c6fd9462
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
---

# sharepoint-masterpage-disclosure: Microsoft SharePoint - Master Page Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pjtRT_hP32sEQiLfsb3G983JLjKAqU9u5vl3fFI4PFOXohTOSDv0J04kMBVeIlOwek9Uw-rVeN0PQtTVUxfVE32GI_s_7AHqK71H58WMNJ5njcgJx0D0zQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Microsoft SharePoint
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Detected exposed SharePoint Master Page endpoints.

## PoC

```yaml
id: sharepoint-masterpage-disclosure

info:
  name: Microsoft SharePoint - Master Page Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Detected exposed SharePoint Master Page endpoints.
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
      - "{{BaseURL}}/_catalogs/masterpage/Forms/AllItems.aspx"
      - "{{BaseURL}}/_catalogs/15/masterpage/Forms/AllItems.aspx"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - contains_all(body, "Master Page Gallery", "Recycle")
        condition: and
# digest: 4b0a00483046022100cf4f7e6e2bdb699a59f76ccd98f64e55c94f082463559b23528acb7b4fb5beb3022100a0d7b6f3e267a0ca73ac7456ff8f89e9c5484d98e9e71a9162352b2aba4fe8f2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sharepoint-masterpage-disclosure-microsoft-sharepoint-master-page-disclosure.yaml`](../../pocs/2025/2025_sharepoint-masterpage-disclosure-microsoft-sharepoint-master-page-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-masterpage-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://cve.imfht.com/poc_detail/a4bdf430b856d1043df8f346ed499578c6fd9462
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
