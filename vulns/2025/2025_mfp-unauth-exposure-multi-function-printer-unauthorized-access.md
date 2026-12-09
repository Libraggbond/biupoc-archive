---
title: 'mfp-unauth-exposure: Multi-function Printer - Unauthorized Access'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Multi-function Printer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mfp-unauth-exposure.yaml
biupoc_url: https://poc.biu.life/ti/B7txB2b2BxnaSGc-k3DwaNmrvMufbauhOK-Gyz3l_aqaRBEEMM2lSDj9E_6qoL2ljqRP9Y9w12B0bHdYTzk3j1RussObTw0PZ5lbVJE1jC0Rj4lZKHU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mfp-unauth-exposure.yaml
- https://cve.imfht.com/poc_detail/328ba8f4aa17b7c97e5c9dfd7a7184960bfbb31d
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://dariusfreamon.wordpress.com/2026/03/
---

# mfp-unauth-exposure: Multi-function Printer - Unauthorized Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B7txB2b2BxnaSGc-k3DwaNmrvMufbauhOK-Gyz3l_aqaRBEEMM2lSDj9E_6qoL2ljqRP9Y9w12B0bHdYTzk3j1RussObTw0PZ5lbVJE1jC0Rj4lZKHU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Multi-function Printer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthorized access to MFP (Multi-function printer) using eSCL protocol allows attackers to scan documents left physically in the printer and send them to an arbitrary location. Furthermore, exposure of this endpoint allows attackers to gather information about the printer, serial number, model, and possibly pull documents scanned by legitimate users.

## PoC

```yaml
id: mfp-unauth-exposure

info:
  name: Multi-function Printer - Unauthorized Access
  author: matejsmycka
  severity: medium
  description: |
    Unauthorized access to MFP (Multi-function printer) using eSCL protocol allows attackers to scan documents left physically in the printer and send them to an arbitrary location. Furthermore, exposure of this endpoint allows attackers to gather information about the printer, serial number, model, and possibly pull documents scanned by legitimate users.
  reference:
    - https://wiki.debian.org/eSCL
    - https://support.princh.com/en/the-onboarding-process-1
    - https://mopria.org/spec-download
    - https://github.com/xJonathanLEI/escl-rs
  metadata:
    max-request: 1
    verified: true
  tags: network,iot,printer,misconfig,escl,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/eSCL/ScannerCapabilities"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "xmlns:pwg="
          - "<scan:ScannerCapabilities"
        condition: and

      - type: word
        part: header
        words:
          - "application/xml"
          - "text/xml"
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        group: 1
        regex:
          - '<(?:pwg:)?SerialNumber>([^<]+)</(?:pwg:)?SerialNumber>'
          - '<(?:pwg:)?Model>([^<]+)</(?:pwg:)?Model>'
          - '<(?:pwg:)?MakeAndModel>([^<]+)</(?:pwg:)?MakeAndModel>'
# digest: 4a0a0047304502207f51478a35486245a4d6799a4040bbf0c5b4ba327d8aa065751057fdec90a7c40221008dd5e9b91494cdfc96e3bc6452dbd7816a24a9cf3fecb140cfdbe2e5feb91ab6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mfp-unauth-exposure-multi-function-printer-unauthorized-access.yaml`](../../pocs/2025/2025_mfp-unauth-exposure-multi-function-printer-unauthorized-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mfp-unauth-exposure.yaml
- https://cve.imfht.com/poc_detail/328ba8f4aa17b7c97e5c9dfd7a7184960bfbb31d
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://dariusfreamon.wordpress.com/2026/03/
