---
title: 'sensitive-storage-data-expose: Sensitive Storage Data - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: sensitive-storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/sensitive-storage-exposure.yaml
biupoc_url: https://poc.biu.life/ti/fViiJQA9J8PN2yt4Zi69h7PF1r27X9HSQaH0419x0A5EuyRnIDDIv_SrFDLwegZAcUAYhQ4WOfuNdGAO-mpxlC3l0o-zvW5hizE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/sensitive-storage-exposure.yaml
---

# sensitive-storage-data-expose: Sensitive Storage Data - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fViiJQA9J8PN2yt4Zi69h7PF1r27X9HSQaH0419x0A5EuyRnIDDIv_SrFDLwegZAcUAYhQ4WOfuNdGAO-mpxlC3l0o-zvW5hizE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：sensitive-storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A generic search for 'storage' in sensitive key files, file names, logs, etc., returned a match.

## PoC

```yaml
id: sensitive-storage-data-expose

info:
  name: Sensitive Storage Data - Detect
  author: pussycat0x
  severity: medium
  description: A generic search for 'storage' in sensitive key files, file names, logs, etc., returned a match.
  reference:
    - https://www.exploit-db.com/ghdb/6304
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 6
  tags: expose,listing,config,logs,storage,edb,files,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/storage/"
      - "{{BaseURL}}/api_smartapp/storage/"
      - "{{BaseURL}}/equipbid/storage/"
      - "{{BaseURL}}/server/storage/"
      - "{{BaseURL}}/intikal/storage/"
      - "{{BaseURL}}/elocker_old/storage/"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of"
          - "oauth-private.key"
          - "oauth-private.key"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100aaaf0580a47c061115e5ea083e115e1dd131c484ef01155276a32a9ad2c2b410022100b7d103471a06e8c7364e2fbcee40b458d8ebb959b09ba62309de43d6e029206d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sensitive-storage-data-expose-sensitive-storage-data-detect.yaml`](../../pocs/2025/2025_sensitive-storage-data-expose-sensitive-storage-data-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/sensitive-storage-exposure.yaml
