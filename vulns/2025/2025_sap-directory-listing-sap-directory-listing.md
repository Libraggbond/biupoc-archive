---
title: 'sap-directory-listing: SAP Directory Listing'
cve: ''
severity: 中危
type: ''
vendor: ''
product: sap directory listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sap/sap-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/FM8KlvbhY-dPqsGNUs7PKVkmgzuia8bgI-VIiRlkc0D10qaU2ddwSwnabIhHOkTNp0clTtlKiAFP
references:
- https://github.com/jaeles-project/jaeles-signatures/blob/master/common/sap-directory-listing.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/sap-directory-listing.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/sap-directory-listing.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/jaeles/vulnscan/medium/sap-directory-listing.yaml
- https://community.sap.com/t5/application-development-and-automation-discussions/directory-listing-of-application-server/m-p/7030044
- https://stackoverflow.com/questions/152919/get-the-contents-of-a-application-server-directory
- https://help.sap.com/docs/SLTOOLSET/910828cec5d14d6685da380aec1dc4ae/d8d6abf3dceb45b9aa7b5f4e44b0d4b4.html
---

# sap-directory-listing: SAP Directory Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FM8KlvbhY-dPqsGNUs7PKVkmgzuia8bgI-VIiRlkc0D10qaU2ddwSwnabIhHOkTNp0clTtlKiAFP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：sap directory listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SAP Directory Listing is enabled.

## PoC

```yaml
id: sap-directory-listing

info:
  name: SAP Directory Listing
  author: dhiyaneshDK
  severity: medium
  description: SAP Directory Listing is enabled.
  metadata:
    max-request: 1
  tags: sap,listing,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/irj/go/km/navigation/'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'title="~system"'
          - 'NetWeaver'
        condition: and

      - type: status
        status:
          - 200

      - type: word
        words:
          - "text/html"
        part: header
# digest: 4a0a00473045022100b7b95acb3eaa10b6b2a21856b4b4f5e25b3496c8cfad5a122c764868fde4bd8f0220386176fbb2a3f064a60cdf53a0dd3024317f5be4b705fd27bd34251d9389aaf9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sap-directory-listing-sap-directory-listing.yaml`](../../pocs/2025/2025_sap-directory-listing-sap-directory-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sap/sap-directory-listing.yaml
- https://github.com/jaeles-project/jaeles-signatures/blob/master/common/sap-directory-listing.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/sap-directory-listing.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/sap-directory-listing.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/jaeles/vulnscan/medium/sap-directory-listing.yaml
- https://community.sap.com/t5/application-development-and-automation-discussions/directory-listing-of-application-server/m-p/7030044
- https://stackoverflow.com/questions/152919/get-the-contents-of-a-application-server-directory
- https://help.sap.com/docs/SLTOOLSET/910828cec5d14d6685da380aec1dc4ae/d8d6abf3dceb45b9aa7b5f4e44b0d4b4.html
