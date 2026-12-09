---
title: 'wordpress-db-exposure: WordPress Database Backup File - Exposure'
cve: ''
severity: 高危
type: ''
vendor: wordpress
product: wordpress
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/wordpress-db-exposure.yaml
biupoc_url: https://poc.biu.life/ti/ua0DKTA9T-KoMZoSjUty0ETVi2nN_gTyU5vorf1JypZF_6OttL1MtpJGMrii4PJWJI1TQyabSgfDwe-XzrW3L-FvP6DURGqB5G19YYqihg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/wordpress-db-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-database-backup-file-exposure_28338
- https://docs.escape.tech/documentation/reference/vulnerabilities/wordpress_db_backup/
- https://s4e.io/tools/wordpress-database-backup-file-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://docs.escape.tech/documentation/platform/vulnerabilities/wordpress_db_backup_listing/
---

# wordpress-db-exposure: WordPress Database Backup File - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ua0DKTA9T-KoMZoSjUty0ETVi2nN_gTyU5vorf1JypZF_6OttL1MtpJGMrii4PJWJI1TQyabSgfDwe-XzrW3L-FvP6DURGqB5G19YYqihg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：wordpress
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected WordPress database backup files that were publicly accessible, exposing sensitive data including user credentials, email addresses, and site content.

## PoC

```yaml
id: wordpress-db-exposure

info:
  name: WordPress Database Backup File - Exposure
  author: 0x_Akoko
  severity: high
  description: |
    Detected WordPress database backup files that were publicly accessible, exposing sensitive data including user credentials, email addresses, and site content.
  reference:
    - https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload
    - https://wordpress.org/support/article/backing-up-your-database/
  classification:
    cwe-id: CWE-200
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
  metadata:
    verified: true
    max-request: 12
  tags: exposure,wordpress,backup,database,sql,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"

    payloads:
      paths:
        - "/backup.sql"
        - "/database.sql"
        - "/db.sql"
        - "/dump.sql"
        - "/mysql.sql"
        - "/{{Hostname}}.sql"
        - "/wp-content/uploads/backup.sql"
        - "/wp-content/uploads/database.sql"
        - "/wp-content/uploads/dump.sql"
        - "/wp-content/uploads/{{Hostname}}.sql"
        - "/wp-content/database.sql"
        - "/backups/database.sql"

    max-size: 102400 # 100KB - Size in bytes - Max Size to read from server response
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(content_type, "application/x-sql")'
          - 'contains_any(body, "CREATE TABLE", "INSERT INTO", "DROP TABLE", "MySQL", "phpMyAdmin")'
        condition: and
# digest: 4a0a00473045022100a38ff21b04f9f5bd468f7a20d05f4fb1098e4a7ecaa94e2a9d3e9de5dda63db202206e2a2730302d43e35f3cf25a6f6cc4ee8e0b747f5d0c630b59466afd8712ae3e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_wordpress-db-exposure-wordpress-database-backup-file-exposure.yaml`](../../pocs/2026/2026_wordpress-db-exposure-wordpress-database-backup-file-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/wordpress-db-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-database-backup-file-exposure_28338
- https://docs.escape.tech/documentation/reference/vulnerabilities/wordpress_db_backup/
- https://s4e.io/tools/wordpress-database-backup-file-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://docs.escape.tech/documentation/platform/vulnerabilities/wordpress_db_backup_listing/
