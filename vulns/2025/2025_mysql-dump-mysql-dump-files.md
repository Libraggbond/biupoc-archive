---
title: 'mysql-dump: MySQL - Dump Files'
cve: ''
severity: 中危
type: ''
vendor: oracle
product: MySQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/mysql-dump.yaml
biupoc_url: https://poc.biu.life/ti/-Tzje4fZZQx8-lMG-w8gWEoJiMCtCm4hh7LjwIY8KRMRan3G_BuQ11QRRlNlDP3ukdzwGg
references:
- https://dev.mysql.com/doc/refman/8.4/en/mysqldump-sql-format.html
- https://dev.mysql.com/doc/refman/9.2/en/mysqldump.html
- https://stackoverflow.com/questions/13484667/export-mysql-dump-from-command-line
- https://www.digitalocean.com/community/tutorials/how-to-import-and-export-databases-in-mysql-or-mariadb
- https://simplebackups.com/blog/the-complete-mysqldump-guide-with-examples
- https://linuxize.com/post/how-to-back-up-and-restore-mysql-databases-with-mysqldump/
- https://www.devart.com/dbforge/mysql/studio/backup-mysql-database.html
- https://mariadb.com/docs/server/clients-and-utilities/backup-restore-and-import-clients/mariadb-dump
---

# mysql-dump: MySQL - Dump Files

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-Tzje4fZZQx8-lMG-w8gWEoJiMCtCm4hh7LjwIY8KRMRan3G_BuQ11QRRlNlDP3ukdzwGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：MySQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A MySQL dump file was found

## PoC

```yaml
id: mysql-dump

info:
  name: MySQL - Dump Files
  author: geeknik,dwisiswant0,ELSFA7110,mastercho
  severity: medium
  description: A MySQL dump file was found
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 21
  tags: exposure,backup,mysql,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/1.sql"
        - "/backup.sql"
        - "/database.sql"
        - "/data.sql"
        - "/db_backup.sql"
        - "/dbdump.sql"
        - "/db.sql"
        - "/dump.sql"
        - "/{{Hostname}}.sql"
        - "/{{Hostname}}_db.sql"
        - "/localhost.sql"
        - "/mysqldump.sql"
        - "/mysql.sql"
        - "/site.sql"
        - "/sql.sql"
        - "/temp.sql"
        - "/translate.sql"
        - "/users.sql"
        - "/www.sql"
        - "/wp-content/uploads/dump.sql"
        - "/wp-content/mysql.sql"

    headers:
      Range: "bytes=0-3000"
    max-size: 2000 # Size in bytes - Max Size to read from server response

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - "(?m)(?:DROP|CREATE|(?:UN)?LOCK) TABLE|INSERT INTO"
        part: body

      - type: status
        status:
          - 200
          - 206
        condition: or
# digest: 4a0a004730450220742fe4186e8a760f081b2fcee81c384a4f00fcae293c410b879afdd9fbfc2219022100f54c54c0cd1787b0b9b7a240350a02fa3783292c59bcc7ce68bbc9d28cf798fc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mysql-dump-mysql-dump-files.yaml`](../../pocs/2025/2025_mysql-dump-mysql-dump-files.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/mysql-dump.yaml
- https://dev.mysql.com/doc/refman/8.4/en/mysqldump-sql-format.html
- https://dev.mysql.com/doc/refman/9.2/en/mysqldump.html
- https://stackoverflow.com/questions/13484667/export-mysql-dump-from-command-line
- https://www.digitalocean.com/community/tutorials/how-to-import-and-export-databases-in-mysql-or-mariadb
- https://simplebackups.com/blog/the-complete-mysqldump-guide-with-examples
- https://linuxize.com/post/how-to-back-up-and-restore-mysql-databases-with-mysqldump/
- https://www.devart.com/dbforge/mysql/studio/backup-mysql-database.html
- https://mariadb.com/docs/server/clients-and-utilities/backup-restore-and-import-clients/mariadb-dump
