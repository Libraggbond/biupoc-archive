---
title: 'xprober-service: X Prober Server - Information Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: xprober service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/xprober-service.yaml
biupoc_url: https://poc.biu.life/ti/w7JJaS03H5R3yC7Swx4dlQzfb92mAxkrEPy-GzhV7FsOKSLtMktHAZJBLAFMPJdmt-VZRsBGWvTsrBRThr52jUM35ThB6RAZIKA_
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/xprober-service.yaml
- https://github.com/sobinge/nuclei-templates
- https://github.com/Elsfa7-110/kenzer-templates
- https://www.scribd.com/document/750003702/nykaa
---

# xprober-service: X Prober Server - Information Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w7JJaS03H5R3yC7Swx4dlQzfb92mAxkrEPy-GzhV7FsOKSLtMktHAZJBLAFMPJdmt-VZRsBGWvTsrBRThr52jUM35ThB6RAZIKA_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：xprober service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

X Prober Server information disclosure was detected.

## PoC

```yaml
id: xprober-service

info:
  name: X Prober Server - Information Disclosure
  author: pdteam
  severity: medium
  description: X Prober Server information disclosure was detected.
  reference:
    - https://github.com/kmvan/x-prober
    - https://twitter.com/bugbounty_tips/status/1339984643517423616
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/xprober.php"

    matchers:
      - type: word
        words:
          - '"appName":"X Prober"'
          - '<title>X Prober'
        condition: and
# digest: 4a0a00473045022100c38f31b690e50fc63847ab6a6e1a249844a9f824777f2f4a7cd681bc363c683402202491aa5d56e196dbf90115e19270ee85e9108d257bdb70a07ca337079a51fc45:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_xprober-service-x-prober-server-information-disclosure.yaml`](../../pocs/2025/2025_xprober-service-x-prober-server-information-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/xprober-service.yaml
- https://github.com/sobinge/nuclei-templates
- https://github.com/Elsfa7-110/kenzer-templates
- https://www.scribd.com/document/750003702/nykaa
