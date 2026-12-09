---
title: 'zip-backup-files: Compressed Backup File - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: zip backup files
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/zip-backup-files.yaml
biupoc_url: https://poc.biu.life/ti/7XB655z22DRgQnrTrnt3qf2SvWATo6ZMIXNAWNuJjgX1bRdUAqVlnBnCrAVQ6GKDk0UKoaFwCsZfe0WVd6UbexLXM8E
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/issues/3610
- https://superuser.com/questions/1932679/7-zip-for-backup-compression-how-corruption-resistant-is-it
- https://blog.joshlemon.com.au/forensically-analyzing-zip-compressed-files-7ebe4e9c1647
- https://www.handybackup.net/zip-backup.shtml
- https://www.2brightsparks.com/resources/articles/compression.html
- https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/backup-compression-sql-server
- https://www.powergrep.com/zip.html
---

# zip-backup-files: Compressed Backup File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7XB655z22DRgQnrTrnt3qf2SvWATo6ZMIXNAWNuJjgX1bRdUAqVlnBnCrAVQ6GKDk0UKoaFwCsZfe0WVd6UbexLXM8E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：zip backup files
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple compressed backup files were detected.

## PoC

```yaml
id: zip-backup-files

info:
  name: Compressed Backup File - Detect
  author: toufik-airane,dwisiswant0,ffffffff0x,pwnhxl,mastercho
  severity: medium
  description: Multiple compressed backup files were detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1305
  tags: exposure,backup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/{{FILENAME}}.{{EXT}}"

    attack: clusterbomb
    payloads:
      FILENAME:
        - "{{FQDN}}" # www.example.com
        - "{{RDN}}" #
        - "{{DN}}" # example
        - "{{SD}}" # www
        - "{{date_time('%Y')}}" # 2023
        - "ROOT" # tomcat
        - "wwwroot"
        - "htdocs"
        - "www"
        - "html"
        - "web"
        - "webapps"
        - "public"
        - "public_html"
        - "uploads"
        - "website"
        - "api"
        - "test"
        - "app"
        - "backup"
        - "backup_1"
        - "backup_2"
        - "backup_3"
        - "backup_4"
        - "backups"
        - "bin"
        - "temp"
        - "bak"
        - "db"
        - "sql"
        - "dump"
        - "database"
        - "Release"
        - "inetpub"
        - "package"
        - "tmp"
        - "db"
        - "data"
        - "ftp"
        - "output"
        - "admin"
        - "upload"
        - "src"
        - "conf/conf"
        - "old"

      EXT:
        - "tar"
        - "7z"
        - "bz2"
        - "gz"
        - "lz"
        - "rar"
        - "tar.gz"
        - "tar.bz2"
        - "xz"
        - "zip"
        - "z"
        - "Z"
        - "tar.z"
        - "tgz"
        - "db"
        - "jar"
        - "sqlite"
        - "sqlitedb"
        - "sql.7z"
        - "sql.bz2"
        - "sql.gz"
        - "sql.lz"
        - "sql.rar"
        - "sql.tar.gz"
        - "sql.xz"
        - "sql.zip"
        - "sql.z"
        - "sql.tar.z"
        - "war"
    max-size: 500 # Size in bytes - Max Size to read from server response

    matchers-condition: and
    matchers:
      - type: binary
        binary:
          - "7573746172202000" # tar
          - "7573746172003030" # tar
          - "377ABCAF271C" # 7z
          - "314159265359" # bz2
          - "53514c69746520666f726d6174203300" # SQLite format 3.
          - "1f8b" # gz tar.gz
          - "526172211A0700" # rar RAR archive version 1.50
          - "526172211A070100" # rar RAR archive version 5.0
          - "FD377A585A0000" # xz tar.xz
          - "1F9D" # z tar.z
          - "1FA0" # z tar.z
          - "4C5A4950" # lz
          - "504B0304" # zip
        condition: or
        part: body

      - type: regex
        regex:
          - "application/[-\\w.]+"
        part: header

      - type: status
        status:
          - 200
# digest: 490a004630440220282f2337bf193971f75703fcef230a54161419e65d37ebe2999dd85494bd5cb902207b4a40c251dda6eb65bef62271ef2d3cf31a427d2fdac57f538f4b5db1759f0d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zip-backup-files-compressed-backup-file-detect.yaml`](../../pocs/2025/2025_zip-backup-files-compressed-backup-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/zip-backup-files.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/issues/3610
- https://superuser.com/questions/1932679/7-zip-for-backup-compression-how-corruption-resistant-is-it
- https://blog.joshlemon.com.au/forensically-analyzing-zip-compressed-files-7ebe4e9c1647
- https://www.handybackup.net/zip-backup.shtml
- https://www.2brightsparks.com/resources/articles/compression.html
- https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/backup-compression-sql-server
- https://www.powergrep.com/zip.html
