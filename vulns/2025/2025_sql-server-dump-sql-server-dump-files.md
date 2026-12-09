---
title: 'sql-server-dump: SQL Server - Dump Files'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: sql server dump
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/sql-server-dump.yaml
biupoc_url: https://poc.biu.life/ti/FmKN0KM-8uZif072ZI1xD_iT9OiX49MtRlZRYinmwNjW5JkkGpNTJMbIDRWscf8AYaqhZWprO3AOyqo
references:
- https://learn.microsoft.com/en-us/troubleshoot/sql/tools/use-sqldumper-generate-dump-file
- https://dba.stackexchange.com/questions/87112/the-sql-server-log-folder-is-expanding-because-of-the-sql-dump-files-what-to-do
- https://blog.sqlauthority.com/2017/11/08/sql-server-many-sqldump-files-consuming-lot-disk-space/
- https://www.brentozar.com/archive/2019/02/what-should-you-do-about-memory-dumps/
- https://stackoverflow.com/questions/5026990/best-easiest-way-to-make-a-sql-server-dump-and-import-that-dump-in-another-sql
- https://www.dbi-services.com/blog/sql-server-how-do-monitor-sql-dumps/
- https://learn.microsoft.com/en-us/sql/relational-databases/system-dynamic-management-views/sys-dm-server-memory-dumps-transact-sql
- https://serverfault.com/questions/147638/how-to-dump-a-microsoft-sql-server-database-to-a-sql-script
- https://joeydantoni.com/2017/08/08/analyzing-your-dump-files/
- https://erikdarling.com/dumping-call-stacks/
---

# sql-server-dump: SQL Server - Dump Files

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FmKN0KM-8uZif072ZI1xD_iT9OiX49MtRlZRYinmwNjW5JkkGpNTJMbIDRWscf8AYaqhZWprO3AOyqo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：sql server dump
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A SQL Server dump file was found

## PoC

```yaml
id: sql-server-dump

info:
  name: SQL Server - Dump Files
  author: userdehghani
  severity: medium
  description: |
    A SQL Server dump file was found
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 21
  tags: exposure,backup,sql-server,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"

    payloads:
      paths:
        - "/sa.bak"
        - "/wwwroot.bak"
        - "/backup.bak"
        - "/database.bak"
        - "/data.bak"
        - "/db_backup.bak"
        - "/dbdump.bak"
        - "/db.bak"
        - "/dump.bak"
        - "/{{Hostname}}.bak"
        - "/{{Hostname}}_db.bak"
        - "/localhost.bak"
        - "/mysqldump.bak"
        - "/mysql.bak"
        - "/site.bak"
        - "/sql.bak"
        - "/temp.bak"
        - "/translate.bak"
        - "/users.bak"
        - "/www.bak"
        - "/wp-content/uploads/dump.bak"
        - "/wp-content/mysql.bak"

    headers:
      Range: "bytes=0-500"
    max-size: 500 # Size in bytes - Max Size to read from server response

    matchers-condition: and
    matchers:
      - type: binary
        part: body
        binary:
          - "54415045" # Microsoft Tape Format

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204c0eacdb4512e9f3f8dfe3e2c810e9ee7e333949d454ea265668b428da147d64022100a7700e77f6374ffcb80fd9b62b3f0f99b2f754b7a8fe5fae7eea24de218cb5ac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sql-server-dump-sql-server-dump-files.yaml`](../../pocs/2025/2025_sql-server-dump-sql-server-dump-files.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/sql-server-dump.yaml
- https://learn.microsoft.com/en-us/troubleshoot/sql/tools/use-sqldumper-generate-dump-file
- https://dba.stackexchange.com/questions/87112/the-sql-server-log-folder-is-expanding-because-of-the-sql-dump-files-what-to-do
- https://blog.sqlauthority.com/2017/11/08/sql-server-many-sqldump-files-consuming-lot-disk-space/
- https://www.brentozar.com/archive/2019/02/what-should-you-do-about-memory-dumps/
- https://stackoverflow.com/questions/5026990/best-easiest-way-to-make-a-sql-server-dump-and-import-that-dump-in-another-sql
- https://www.dbi-services.com/blog/sql-server-how-do-monitor-sql-dumps/
- https://learn.microsoft.com/en-us/sql/relational-databases/system-dynamic-management-views/sys-dm-server-memory-dumps-transact-sql
- https://serverfault.com/questions/147638/how-to-dump-a-microsoft-sql-server-database-to-a-sql-script
- https://joeydantoni.com/2017/08/08/analyzing-your-dump-files/
- https://erikdarling.com/dumping-call-stacks/
