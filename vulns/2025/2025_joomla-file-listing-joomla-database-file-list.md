---
title: 'joomla-file-listing: Joomla! Database File List'
cve: ''
severity: 中危
type: ''
vendor: joomla
product: Joomla Database File List
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/joomla-file-listing.yaml
biupoc_url: https://poc.biu.life/ti/6e4YLjCiNJdmARWD2UqRePUPEFOYf0Rv183C8HPBEYuOh7tgxD7SSId7iBEpjzNdjqtB22Xy5v3Nxib6QFkYGGw
references:
- https://www.scribd.com/document/750003702/nykaa
- https://extensions.joomla.org/extension/easy-folder-listing/
- https://extensions.joomla.org/extension/advanced-folder-listing/
- https://forum.joomla.org/viewtopic.php?t=552114
- https://www.itoctopus.com/which-joomla-file-is-the-database
- https://docs.joomla.org/Selecting_data_using_JDatabase
- https://www.youtube.com/watch?v=jHSSV54tPvs
- https://www.joomteam.co.uk/joomla-magazine/accessing-your-joomla-database-with-phpmyadmin
- https://sas-it.rutgers.edu/how-to-guides/web-development-documentation/web-development/108-joomla/171-pdfs-and-files-in-joomla/1028-overview-where-does-joomla-store-files-joomla-4
---

# joomla-file-listing: Joomla! Database File List

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6e4YLjCiNJdmARWD2UqRePUPEFOYf0Rv183C8HPBEYuOh7tgxD7SSId7iBEpjzNdjqtB22Xy5v3Nxib6QFkYGGw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Joomla Database File List
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A Joomla! database directory /libraries/joomla/database/ was found exposed and has directory indexing enabled.

## PoC

```yaml
id: joomla-file-listing

info:
  name: Joomla! Database File List
  author: iampritam
  severity: medium
  description: A Joomla! database directory /libraries/joomla/database/ was found exposed and has directory indexing enabled.
  remediation: Disable directory indexing on the /libraries/joomla/database/ directory or remove the content from the web root. If the databases can be download, rotate any credentials contained in the databases.
  reference:
    - https://www.exploit-db.com/ghdb/6377
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-548
  metadata:
    max-request: 1
  tags: exposure,joomla,listing,database,edb,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/libraries/joomla/database/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /libraries/joomla/database"
          - "Parent Directory"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207d0c388739af82de3d2382af80ff6d1c20202f648bafc3476e963d02a0dcfc75022100b9ac5aefc6996cb53b4c98abf563f5e41d032caed99a884bcb5683aa1c09b220:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_joomla-file-listing-joomla-database-file-list.yaml`](../../pocs/2025/2025_joomla-file-listing-joomla-database-file-list.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/joomla-file-listing.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://extensions.joomla.org/extension/easy-folder-listing/
- https://extensions.joomla.org/extension/advanced-folder-listing/
- https://forum.joomla.org/viewtopic.php?t=552114
- https://www.itoctopus.com/which-joomla-file-is-the-database
- https://docs.joomla.org/Selecting_data_using_JDatabase
- https://www.youtube.com/watch?v=jHSSV54tPvs
- https://www.joomteam.co.uk/joomla-magazine/accessing-your-joomla-database-with-phpmyadmin
- https://sas-it.rutgers.edu/how-to-guides/web-development-documentation/web-development/108-joomla/171-pdfs-and-files-in-joomla/1028-overview-where-does-joomla-store-files-joomla-4
