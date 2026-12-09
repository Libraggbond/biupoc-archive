---
title: 'phpmyadmin-server-import: PhpMyAdmin Server Import'
cve: ''
severity: 高危
type: ''
vendor: ''
product: phpmyadmin-server-import
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/phpmyadmin-server-import.yaml
biupoc_url: https://poc.biu.life/ti/qLB1mGGtTLWeP0iGVOJ_628IP59LarLhTn6tFFASELyMj8Sa_8c1oL1FmoI_5EoOKo9RfLtV9Clsg85sUt-JO4I
references:
- https://s4e.io/tools/unauth-phpmyadmin-server-import-vulnerability-scanner
- https://docs.phpmyadmin.net/en/latest/import_export.html
- https://serverfault.com/questions/200843/how-to-use-phpmyadmin-to-import-export-from-to-the-server-it-runs-on
- https://www.ddosi.org/afrog/
- https://docs.phpmyadmin.net/en/latest/config.html
- https://help.one.com/hc/en-us/articles/115005588189-How-do-I-import-a-database-to-phpMyAdmin
- https://support.cpanel.net/hc/en-us/articles/360055713714-How-to-import-and-export-databases-via-PHPMyAdmin
---

# phpmyadmin-server-import: PhpMyAdmin Server Import

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qLB1mGGtTLWeP0iGVOJ_628IP59LarLhTn6tFFASELyMj8Sa_8c1oL1FmoI_5EoOKo9RfLtV9Clsg85sUt-JO4I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phpmyadmin-server-import
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Finds Unauthenticated PhpMyAdmin Server Import Pages.

## PoC

```yaml
id: phpmyadmin-server-import

info:
  name: PhpMyAdmin Server Import
  author: Cristi vlad
  severity: high
  description: |-
    Finds Unauthenticated PhpMyAdmin Server Import Pages.
  tags: phpmyadmin,server,import
  created: 2023/10/13

rules:
  r0:
    request:
      method: GET
      path: /pma/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r1:
    request:
      method: GET
      path: /phpmyadmin/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r2:
    request:
      method: GET
      path: /phpMyAdmin 2/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r3:
    request:
      method: GET
      path: /db/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r4:
    request:
      method: GET
      path: /server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r5:
    request:
      method: GET
      path: /PMA/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r6:
    request:
      method: GET
      path: /admin/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r7:
    request:
      method: GET
      path: /admin/pma/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r8:
    request:
      method: GET
      path: /phpMyAdmin/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
  r9:
    request:
      method: GET
      path: /admin/phpMyAdmin/server_import.php
    expression: |
      response.status == 200 && response.body.bcontains(b'File to import') && response.body.bcontains(b'Location of the text file')
expression: r0() || r1() || r2() || r3() || r4() || r5() || r6() || r7() || r8() || r9()
```

独立文件：[`pocs/2025/2025_phpmyadmin-server-import-phpmyadmin-server-import.yaml`](../../pocs/2025/2025_phpmyadmin-server-import-phpmyadmin-server-import.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/phpmyadmin-server-import.yaml
- https://s4e.io/tools/unauth-phpmyadmin-server-import-vulnerability-scanner
- https://docs.phpmyadmin.net/en/latest/import_export.html
- https://serverfault.com/questions/200843/how-to-use-phpmyadmin-to-import-export-from-to-the-server-it-runs-on
- https://www.ddosi.org/afrog/
- https://docs.phpmyadmin.net/en/latest/config.html
- https://help.one.com/hc/en-us/articles/115005588189-How-do-I-import-a-database-to-phpMyAdmin
- https://support.cpanel.net/hc/en-us/articles/360055713714-How-to-import-and-export-databases-via-PHPMyAdmin
