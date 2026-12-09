---
title: 'db-xml-file: db.xml File - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: db-xml-file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/db-xml-file.yaml
biupoc_url: https://poc.biu.life/ti/DHt2nKdAFcF12_sBGmrQuk8B5QEToSLrjMtfzusZXYn3Tps-L1nFRgi0BEk9N5Z_h-SpaKel
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://legacy-documentation.concrete5.org/tutorials/creating-and-working-with-db-xml-files
- https://www.ibm.com/docs/en/imdm/11.6.0?topic=files-dbxml-file
---

# db-xml-file: db.xml File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DHt2nKdAFcF12_sBGmrQuk8B5QEToSLrjMtfzusZXYn3Tps-L1nFRgi0BEk9N5Z_h-SpaKel) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：db-xml-file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

db.xml file was detected.

## PoC

```yaml
id: db-xml-file

info:
  name: db.xml File - Detect
  author: tess
  severity: medium
  description: db.xml file was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: misconfig,db,files,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/db.xml"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<ServerName>"
          - "<DBPASS>"
          - "<DBtype>"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402204abfe8b8ac36aa18eb8576aa33cf053e0229f7100b21cc1838518795b71cf0100220735efa07bb9810bb65486cf85ff202cd47d7446b66b804bd3dfb7f83f74aba1b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_db-xml-file-db-xml-file-detect.yaml`](../../pocs/2025/2025_db-xml-file-db-xml-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/db-xml-file.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://legacy-documentation.concrete5.org/tutorials/creating-and-working-with-db-xml-files
- https://www.ibm.com/docs/en/imdm/11.6.0?topic=files-dbxml-file
