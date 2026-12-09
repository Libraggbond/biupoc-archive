---
title: 'ht-deployment: .htdeployment - Files Tree Cache File'
cve: ''
severity: 中危
type: ''
vendor: dg
product: ht deployment
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ht-deployment.yaml
biupoc_url: https://poc.biu.life/ti/8Sj3jC-yJkAWOLSnUtnZXfbYqQqizKx9Q70UnfnbAHqBG5GOg1NGHj1ry-wsZSCsYuINO7VcTiJ5x3NdyG2SnQ
references:
- https://phpfashion.com/en/ftp-deployment-smart-ftp-uploading
- https://github.com/dg/ftp-deployment
- https://packagist.org/packages/dg/ftp-deployment
- https://github.com/dg/ftp-deployment/issues/147
- https://s4e.io/tools/ftp-deployment-exposure-scanner
- https://gitlab.com/pavel.kutac/docker-ftp-deployer/-/blob/master/README.md
- https://github.com/dg/ftp-deployment/blob/master/CLAUDE.md
---

# ht-deployment: .htdeployment - Files Tree Cache File

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8Sj3jC-yJkAWOLSnUtnZXfbYqQqizKx9Q70UnfnbAHqBG5GOg1NGHj1ry-wsZSCsYuINO7VcTiJ5x3NdyG2SnQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ht deployment
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FTP Deployment cache file that contains whole files structure with paths to potentially sensitive files.

## PoC

```yaml
id: ht-deployment

info:
  name: .htdeployment - Files Tree Cache File
  author: Michal-Mikolas
  severity: medium
  description: |
    FTP Deployment cache file that contains whole files structure with paths to potentially sensitive files.
  remediation: Block access to the file using `.htaccess` on the server. The best-practise is to block all the folders/files beginning with `.` except `.well-known` folder.
  reference:
    - https://github.com/dg/ftp-deployment/tree/master
    - https://github.com/dg/ftp-deployment/blob/master/src/Deployment/Deployer.php#L206
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
  metadata:
    verified: true
    max-request: 2
    vendor: dg
    product: ftp-deployment
  tags: files,exposure,php,deployment,cache,dg,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.htdeployment"
      - "{{BaseURL}}/.deployment"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "[config]"
          - "1F 8B"
        condition: or

      - type: word
        part: header
        words:
          - "application/octet-stream"
          - "text/plain"
        condition: or
# digest: 4a0a00473045022100a7e46847957a8f2059a9f836bea489bebb15ac286442ac7cc717bda3ebc8cd460220577df23e25f8cd61a66f8a9a967941339bb519c986a5d3b3d916a7aa121b927f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ht-deployment-htdeployment-files-tree-cache-file.yaml`](../../pocs/2025/2025_ht-deployment-htdeployment-files-tree-cache-file.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ht-deployment.yaml
- https://phpfashion.com/en/ftp-deployment-smart-ftp-uploading
- https://github.com/dg/ftp-deployment
- https://packagist.org/packages/dg/ftp-deployment
- https://github.com/dg/ftp-deployment/issues/147
- https://s4e.io/tools/ftp-deployment-exposure-scanner
- https://gitlab.com/pavel.kutac/docker-ftp-deployer/-/blob/master/README.md
- https://github.com/dg/ftp-deployment/blob/master/CLAUDE.md
