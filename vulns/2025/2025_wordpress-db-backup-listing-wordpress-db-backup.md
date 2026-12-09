---
title: 'wordpress-db-backup-listing: WordPress DB Backup'
cve: ''
severity: 中危
type: ''
vendor: wordpress
product: WordPress DB Backup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-db-backup-listing.yaml
biupoc_url: https://poc.biu.life/ti/W-eJzc4oiIJnS3DZISPbqxgsTrVhQegrlHTPY_ZCLD3BFzjF2RYw73MYxYeBc-XcBu6vdgX3nvqvrcqD8TVF6pw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/wordpress-db-backup-listing.yaml
- https://docs.escape.tech/documentation/platform/vulnerabilities/wordpress_db_backup_listing/
- https://github.com/projectdiscovery/nuclei-templates
- https://wpscan.com/blog/wordpress-database-backup-files/
- https://developer.wordpress.org/advanced-administration/security/backup/database/
- https://github.com/deliciousbrains/wp-db-backup
---

# wordpress-db-backup-listing: WordPress DB Backup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W-eJzc4oiIJnS3DZISPbqxgsTrVhQegrlHTPY_ZCLD3BFzjF2RYw73MYxYeBc-XcBu6vdgX3nvqvrcqD8TVF6pw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：WordPress DB Backup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

WordPress DB Backup plugin exposes db file along with directory listing.

## PoC

```yaml
id: wordpress-db-backup-listing

info:
  name: WordPress DB Backup
  author: Suman_Kar
  severity: medium
  description: WordPress DB Backup plugin exposes db file along with directory listing.
  metadata:
    max-request: 1
  tags: wordpress,backup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/uploads/database-backups/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /"
          - "wp-content/uploads/database-backups"
          - ".sql"
        condition: and
        part: body

      - type: status
        status:
          - 200
# digest: 490a0046304402202c6eddaf77b1727b48c39e2a24c82d28f189a25aad260c277ecd26fe7fc1523402206b6291d3718925f609afcf57b7bbd23235610bd6e1ab438c7e99700e7a6b4c5d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wordpress-db-backup-listing-wordpress-db-backup.yaml`](../../pocs/2025/2025_wordpress-db-backup-listing-wordpress-db-backup.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-db-backup-listing.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/wordpress-db-backup-listing.yaml
- https://docs.escape.tech/documentation/platform/vulnerabilities/wordpress_db_backup_listing/
- https://github.com/projectdiscovery/nuclei-templates
- https://wpscan.com/blog/wordpress-database-backup-files/
- https://developer.wordpress.org/advanced-administration/security/backup/database/
- https://github.com/deliciousbrains/wp-db-backup
