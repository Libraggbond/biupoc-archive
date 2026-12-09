---
title: 'configuration-listing: Sensitive Configuration Files Listing - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: configuration-listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/configuration-listing.yaml
biupoc_url: https://poc.biu.life/ti/DYYDPAobeqPm01qifnjjmrSCnkIn7ASAD709SUDprIkjIDpmcejbEVXPo3Ek_HrolRgXvcNHt55w7U0Hcxt5cFUYGpH6vWomnl8Xj3asCw
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/configuration-listing.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
---

# configuration-listing: Sensitive Configuration Files Listing - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DYYDPAobeqPm01qifnjjmrSCnkIn7ASAD709SUDprIkjIDpmcejbEVXPo3Ek_HrolRgXvcNHt55w7U0Hcxt5cFUYGpH6vWomnl8Xj3asCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：configuration-listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Listing of sensitive configuration files containing items such as usernames, passwords, and IP addresses was detected.

## PoC

```yaml
id: configuration-listing

info:
  name: Sensitive Configuration Files Listing - Detect
  author: j33n1k4
  severity: medium
  description: Listing of sensitive configuration files containing items such as usernames, passwords, and IP addresses was detected.
  reference:
    - https://www.exploit-db.com/ghdb/7014
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,listing,exposure,edb,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /config"
          - "Parent Directory"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e508c283d099d4f3ca6a6f79e1a181722a250d7f23ff9b06b74c0ac904f2357402207f60b222b5e9abd132d01d1331056bc0369b12fbb1606742c52a0cc0b97169f4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_configuration-listing-sensitive-configuration-files-listing-detect.yaml`](../../pocs/2025/2025_configuration-listing-sensitive-configuration-files-listing-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/configuration-listing.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/configuration-listing.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
