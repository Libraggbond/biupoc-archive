---
title: 'sharepoint-site-metadata-disclosure: Microsoft SharePoint - Site Metadata Disclosure'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Microsoft SharePoint
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-site-metadata-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/3OXCq3qvqYDidX54e6PsmPJxg1cfX2iMwtgS76axTIyVPoWbURJXnIxNb73iBl8t_bMJWXMfNx7eVzcjOWdHP5R4N6Rf78a9gef_W3BGa2T-C6mxHjdTFMFacA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-site-metadata-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-sharepoint-site-metadata-disclosure_28179
- https://cve.imfht.com/poc_detail/8ab16ba2f284fb74e681af5727483c5a7b61643c
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# sharepoint-site-metadata-disclosure: Microsoft SharePoint - Site Metadata Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3OXCq3qvqYDidX54e6PsmPJxg1cfX2iMwtgS76axTIyVPoWbURJXnIxNb73iBl8t_bMJWXMfNx7eVzcjOWdHP5R4N6Rf78a9gef_W3BGa2T-C6mxHjdTFMFacA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Microsoft SharePoint
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Detected exposed SharePoint site metadata endpoints.

## PoC

```yaml
id: sharepoint-site-metadata-disclosure

info:
  name: Microsoft SharePoint - Site Metadata Disclosure
  author: 0x_Akoko
  severity: low
  description: |
    Detected exposed SharePoint site metadata endpoints.
  reference:
    - https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/get-to-know-the-sharepoint-rest-service
    - https://medium.com/@ujmalhotra95/tales-of-sharepoint-api-misconfigurations-11073ad384fd
  metadata:
    max-request: 2
    verified: true
    shodan-query: http.title:"SharePoint"
    fofa-query: title="SharePoint"
  tags: sharepoint,microsoft,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_api/site"
      - "{{BaseURL}}/_api/web"

    headers:
      Accept: "application/json;odata=verbose"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "__metadata","WelcomePage") || contains_all(body, "ServerRelativeUrl","Upgrading")'
        condition: and
# digest: 490a0046304402203aaf514f08ae171f188e6dd81171887aeaf0c779fd91a03c4174d8e4225dcfe90220125d164732a0d1d5ebeba3f9c0f671fef1d1f0bfc0c93ac8d11fc8fcf3f79aaa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sharepoint-site-metadata-disclosure-microsoft-sharepoint-site-metadata-disclosure.yaml`](../../pocs/2025/2025_sharepoint-site-metadata-disclosure-microsoft-sharepoint-site-metadata-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/sharepoint-site-metadata-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-sharepoint-site-metadata-disclosure_28179
- https://cve.imfht.com/poc_detail/8ab16ba2f284fb74e681af5727483c5a7b61643c
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://github.com/projectdiscovery/nuclei-templates/releases
