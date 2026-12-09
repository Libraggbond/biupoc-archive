---
title: 'mysql-detect: MySQL Dectect'
cve: ''
severity: 低危
type: ''
vendor: oracle
product: mysql detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/mysql-detect.yaml
biupoc_url: https://poc.biu.life/ti/qzSxbmLIxMVZLdEFGBwzJ0aXDBzcCnLGDRhkqsVZInX1nieHovSTlethGGZUPci4
references:
- https://www.tenable.com/plugins/nessus/10719
- https://dev.mysql.com/doc/refman/8.4/en/mysqlcheck.html
- https://dev.mysql.com/doc/refman/9.6/en/check-table.html
- https://stackoverflow.com/questions/26551785/is-there-a-good-way-to-detect-mysql-is-ready
- https://www.baeldung.com/sql/mysql-detect-locked-tables
- https://askubuntu.com/questions/976915/how-to-check-if-a-database-is-mysql-or-mariadb
---

# mysql-detect: MySQL Dectect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qzSxbmLIxMVZLdEFGBwzJ0aXDBzcCnLGDRhkqsVZInX1nieHovSTlethGGZUPci4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：mysql detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MySQL instance was detected

## PoC

```yaml
id: mysql-detect

info:
  name: MySQL Dectect
  author: zan8in
  severity: info
  verified: true
  description: |-
    MySQL instance was detected
  tags: network,db,mysql
  created: 2024/01/05

set:
  host: request.url.domain
  hostname: request.url.host
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "\n"
    expression: |
      response.raw.ibcontains(b"mysql") || 
      response.raw.ibcontains(b"mariadb")
    extractors:
      - type: regex
        extractor:
          ext: '"(?P<mysql>[0-9]\\.[0-9]{1,2}\\.[0-9]{1,2})".bsubmatch(response.raw)'
          mysql: ext["mysql"]

  r1:
    request:
      type: tcp
      host: "{{host}}:3306"
      data: "\n"
    expression: |
      response.raw.ibcontains(b"mysql") || 
      response.raw.ibcontains(b"mariadb")
    extractors:
      - type: regex
        extractor:
          ext: '"(?P<mysql>[0-9]\\.[0-9]{1,2}\\.[0-9]{1,2})".bsubmatch(response.raw)'
          mysql: ext["mysql"]
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_mysql-detect-mysql-dectect.yaml`](../../pocs/2025/2025_mysql-detect-mysql-dectect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/mysql-detect.yaml
- https://www.tenable.com/plugins/nessus/10719
- https://dev.mysql.com/doc/refman/8.4/en/mysqlcheck.html
- https://dev.mysql.com/doc/refman/9.6/en/check-table.html
- https://stackoverflow.com/questions/26551785/is-there-a-good-way-to-detect-mysql-is-ready
- https://www.baeldung.com/sql/mysql-detect-locked-tables
- https://askubuntu.com/questions/976915/how-to-check-if-a-database-is-mysql-or-mariadb
