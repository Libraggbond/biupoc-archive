---
title: 'mdb-database-file: Microsoft Access Database File - Detect'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Microsoft Access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/fuzzing/mdb-database-file.yaml
biupoc_url: https://poc.biu.life/ti/Dyg4HQyHCiWvKc5zKAMic_7U4EkXpGarn0FR0rMmI1tT0FX1DwpDyQM8POphF2mUPKooCGom31yamT4tdrV7Ouu91eFjw9DML43Q
references:
- https://www.acunetix.com/vulnerabilities/web/microsoft-access-database-file-detected/
- https://docs.escape.tech/documentation/reference/vulnerabilities/mdb_database_file/
- https://github.com/gordthompson/accdb_mdb_header_info
- https://www.lifewire.com/mdb-file-2621974
- https://learn.microsoft.com/en-us/answers/questions/5333526/how-do-i-open-an-old-mdb-file
- https://techcommunity.microsoft.com/discussions/access/opening-a-mdb-file/3468656
- https://www.microsoft.com/en-sg/p/access-data-exporter-mdb-accdb-viewer/9nh8m0n9tzgn
- https://workspace.google.com/marketplace/app/mdb_accdb_viewer_and_reader/676243562646
- https://play.google.com/store/apps/details?id=com.kmsoft.access_db_viewer
- https://eggerapps.at/mdbviewer/docs/en/file-formats.html
---

# mdb-database-file: Microsoft Access Database File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Dyg4HQyHCiWvKc5zKAMic_7U4EkXpGarn0FR0rMmI1tT0FX1DwpDyQM8POphF2mUPKooCGom31yamT4tdrV7Ouu91eFjw9DML43Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Microsoft Access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Microsoft Access database file was detected.

## PoC

```yaml
id: mdb-database-file

info:
  name: Microsoft Access Database File - Detect
  author: pdteam
  severity: medium
  description: Microsoft Access database file was detected.
  reference:
    - https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05.5-Testing_for_MS_Access.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 341
  tags: fuzz,mdb,asp,fuzzing,vuln

http:
  - raw:
      - |
        GET {{mdbPaths}} HTTP/1.1
        Host: {{Hostname}}
        Origin: {{BaseURL}}
        Accept-Language: en-US,en;q=0.9

    payloads:
      mdbPaths: helpers/wordlists/mdb-paths.txt
    threads: 50
    max-size: 500 # Size in bytes - Max Size to read from server response
    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: binary
        binary:
          - "000100005374616E64617264204A657420444200" # mdb
        part: body

      - type: word
        words:
          - "application/x-msaccess"
        part: header

      - type: status
        status:
          - 200
# digest: 490a00463044022001394f6ca49d994ca2a65d9fa95ae684467ae10073c57b53d81ec624a2ba2a6f02203f57d8d426b0e5e8b06d5dc7d4506a81bca5636cf77e8e17df30af5019eddda0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mdb-database-file-microsoft-access-database-file-detect.yaml`](../../pocs/2025/2025_mdb-database-file-microsoft-access-database-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/fuzzing/mdb-database-file.yaml
- https://www.acunetix.com/vulnerabilities/web/microsoft-access-database-file-detected/
- https://docs.escape.tech/documentation/reference/vulnerabilities/mdb_database_file/
- https://github.com/gordthompson/accdb_mdb_header_info
- https://www.lifewire.com/mdb-file-2621974
- https://learn.microsoft.com/en-us/answers/questions/5333526/how-do-i-open-an-old-mdb-file
- https://techcommunity.microsoft.com/discussions/access/opening-a-mdb-file/3468656
- https://www.microsoft.com/en-sg/p/access-data-exporter-mdb-accdb-viewer/9nh8m0n9tzgn
- https://workspace.google.com/marketplace/app/mdb_accdb_viewer_and_reader/676243562646
- https://play.google.com/store/apps/details?id=com.kmsoft.access_db_viewer
- https://eggerapps.at/mdbviewer/docs/en/file-formats.html
