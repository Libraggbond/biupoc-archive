---
title: 'backup-directory-listing: Backup Directory Listing - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Backup Directory Listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/backup-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/nRrp009L5DpR1H6bDUrHI2J-LV5W9tlCtR33ziZKP5mRpUJKlCqUSiNJT3LGlbNAZHtg-GqgK-iKlrW0VLsk3DvX6lM
references:
- https://pentest-tools.com/vulnerabilities-exploits/backup-directory-listing_25832
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/backup-directory-listing.yaml
- https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information
- https://www.invicti.com/learn/directory-listing
- https://www.acunetix.com/blog/articles/directory-listing-information-disclosure/
- https://www.aptive.co.uk/blog/what-is-directory-listing/
---

# backup-directory-listing: Backup Directory Listing - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nRrp009L5DpR1H6bDUrHI2J-LV5W9tlCtR33ziZKP5mRpUJKlCqUSiNJT3LGlbNAZHtg-GqgK-iKlrW0VLsk3DvX6lM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Backup Directory Listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Backup Directory Listing folder was detected.

## PoC

```yaml
id: backup-directory-listing

info:
  name: Backup Directory Listing - Detect
  author: DhiyaneshDK
  severity: low
  description: |
    Backup Directory Listing folder was detected.
  reference:
    - https://www.invicti.com/learn/directory-listing/
    - https://hackerone.com/reports/684838
  metadata:
    verified: true
    max-request: 1
  tags: hackerone,backups,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/backup/"
      - "{{BaseURL}}/php/backup/"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - "Index of .*/backup"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c7cbbcf3023996cbee8c986b744ae7d38b0db40505d46865d4aa38d8c95cd02c02207028ddfffaba5b0918999cdef2e6dcff49e40ffed38b903d75a8820071f795d3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_backup-directory-listing-backup-directory-listing-detect.yaml`](../../pocs/2025/2025_backup-directory-listing-backup-directory-listing-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/backup-directory-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/backup-directory-listing_25832
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/backup-directory-listing.yaml
- https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/04-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information
- https://www.invicti.com/learn/directory-listing
- https://www.acunetix.com/blog/articles/directory-listing-information-disclosure/
- https://www.aptive.co.uk/blog/what-is-directory-listing/
