---
title: 'phpmyadmin-panel: phpMyAdmin Panel'
cve: ''
severity: 低危
type: ''
vendor: ''
product: phpMyAdmin Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/phpmyadmin-panel.yaml
biupoc_url: https://poc.biu.life/ti/oAIRnWOKu8oCArY3S0e0corL2OTl_YszdzmX4270Go3NZ41I36VL9NhdD3lG5jxli0omneU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/phpmyadmin-panel.yaml
- https://www.phpmyadmin.net/
- https://github.com/phpmyadmin/phpmyadmin
- https://hub.docker.com/_/phpmyadmin
- https://www.phpmyadmin.net/downloads/
- https://medium.com/meetcyber/when-phpmyadmin-isnt-hidden-anymore-an-exposed-database-panel-a48c85ad8188
- https://www.phpmyadmin.net/try/
- https://openpanel.com/docs/panel/mysql/phpmyadmin/
- https://help.dreamhost.com/hc/en-us/articles/214395638-phpMyAdmin-overview
- https://docs.cpanel.net/cpanel/databases/phpmyadmin/
---

# phpmyadmin-panel: phpMyAdmin Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oAIRnWOKu8oCArY3S0e0corL2OTl_YszdzmX4270Go3NZ41I36VL9NhdD3lG5jxli0omneU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：phpMyAdmin Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

phpMyAdmin login panel was detected.

## PoC

```yaml
id: phpmyadmin-panel

info:
  name: phpMyAdmin Panel
  author: pdteam
  severity: info
  verified: true
  description: |-
    phpMyAdmin login panel was detected.
  tags: panel,phpmyadmin
  created: 2023/11/30

rules:
  r0:
    request:
      method: GET
      path: /phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r1:
    request:
      method: GET
      path: /phpMyAdmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r2:
    request:
      method: GET
      path: /xampp/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r3:
    request:
      method: GET
      path: /web/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r4:
    request:
      method: GET
      path: /pma/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r5:
    request:
      method: GET
      path: /forum/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r6:
    request:
      method: GET
      path: /php/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r7:
    request:
      method: GET
      path: /phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r8:
    request:
      method: GET
      path: /blog/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r9:
    request:
      method: GET
      path: /apache-default/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r10:
    request:
      method: GET
      path: /administrator/components/com_joommyadmin/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r11:
    request:
      method: GET
      path: /_phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r12:
    request:
      method: GET
      path: /admin/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
  r13:
    request:
      method: GET
      path: /typo3/phpmyadmin/
    expression: response.status == 200 && response.body.bcontains(b'<title>phpMyAdmin</title>')
expression: r0() || r1() || r2() || r3() || r4() || r5() || r6() || r7() || r8() || r9() | r10() || r11() || r12() || r13()
```

独立文件：[`pocs/2025/2025_phpmyadmin-panel-phpmyadmin-panel.yaml`](../../pocs/2025/2025_phpmyadmin-panel-phpmyadmin-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/phpmyadmin-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/phpmyadmin-panel.yaml
- https://www.phpmyadmin.net/
- https://github.com/phpmyadmin/phpmyadmin
- https://hub.docker.com/_/phpmyadmin
- https://www.phpmyadmin.net/downloads/
- https://medium.com/meetcyber/when-phpmyadmin-isnt-hidden-anymore-an-exposed-database-panel-a48c85ad8188
- https://www.phpmyadmin.net/try/
- https://openpanel.com/docs/panel/mysql/phpmyadmin/
- https://help.dreamhost.com/hc/en-us/articles/214395638-phpMyAdmin-overview
- https://docs.cpanel.net/cpanel/databases/phpmyadmin/
