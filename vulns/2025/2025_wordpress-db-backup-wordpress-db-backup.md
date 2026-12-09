---
title: 'wordpress-db-backup: WordPress DB Backup'
cve: ''
severity: 中危
type: ''
vendor: wordpress
product: wordpress-db-backup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-db-backup.yaml
biupoc_url: https://poc.biu.life/ti/dMNPCdMxZunboi7ORVbu5G76LDYBS1asktMCn2OTvWwgav-PZq8bxDpxYHb3N_bQOgYR7AGzkUcj
references:
- https://github.com/deliciousbrains/wp-db-backup
- https://wordpress.org/plugins/wp-db-backup/
- https://wordpress.org/plugins/wp-database-backup/
- https://github.com/ahmedkaludi/wp-database-backup
- https://developer.wordpress.org/advanced-administration/security/backup/database/
- https://docs.wpvip.com/databases/backups/
- https://blogvault.net/backup-wordpress-database/
- https://wp-umbrella.com/blog/how-to-backup-wordpress-database/
---

# wordpress-db-backup: WordPress DB Backup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dMNPCdMxZunboi7ORVbu5G76LDYBS1asktMCn2OTvWwgav-PZq8bxDpxYHb3N_bQOgYR7AGzkUcj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：wordpress-db-backup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template checks for exposed database in wordpress.

## PoC

```yaml
id: wordpress-db-backup

info:
  name: WordPress DB Backup
  author: dwisiswant0
  severity: medium
  description: This template checks for exposed database in wordpress.
  metadata:
    max-request: 1
  tags: wordpress,backups,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/backup-db/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /"
          - ".sql\">"
        condition: and
        part: body

      - type: status
        status:
          - 200
# digest: 4a0a00473045022078abaeb03bff958498a9df9ea429a2fa6451309bb34abdb6f709093a8dc05d7f022100c7025deba3275ec1174c0a518c5fc8d424e2e56af7123193c90832a9802869dc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wordpress-db-backup-wordpress-db-backup.yaml`](../../pocs/2025/2025_wordpress-db-backup-wordpress-db-backup.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-db-backup.yaml
- https://github.com/deliciousbrains/wp-db-backup
- https://wordpress.org/plugins/wp-db-backup/
- https://wordpress.org/plugins/wp-database-backup/
- https://github.com/ahmedkaludi/wp-database-backup
- https://developer.wordpress.org/advanced-administration/security/backup/database/
- https://docs.wpvip.com/databases/backups/
- https://blogvault.net/backup-wordpress-database/
- https://wp-umbrella.com/blog/how-to-backup-wordpress-database/
