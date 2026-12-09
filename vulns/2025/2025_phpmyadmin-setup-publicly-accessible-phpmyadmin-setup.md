---
title: 'phpmyadmin-setup: Publicly Accessible Phpmyadmin Setup'
cve: ''
severity: 中危
type: ''
vendor: phpmyadmin
product: phpmyadmin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/phpmyadmin-setup.yaml
biupoc_url: https://poc.biu.life/ti/oDVnDfNT-fcIzFubQLc21tLjJUm2f9pk2FTD8RB-Rjj3mQd1jlmH7cTLFQClobHxnhme5-d86PZwjPG3-ORw-SxEd2h9
references:
- https://docs.phpmyadmin.net/en/latest/setup.html
- https://www.digitalocean.com/community/tutorials/how-to-install-and-secure-phpmyadmin-on-ubuntu-20-04
- https://medium.com/meetcyber/when-phpmyadmin-isnt-hidden-anymore-an-exposed-database-panel-a48c85ad8188
- https://stackoverflow.com/questions/2631269/how-to-secure-phpmyadmin
- https://superuser.com/questions/758402/making-phpmyadmin-accessible-over-internet
- https://docs.phpmyadmin.net/en/release_5_1_4/setup.html
- https://www.phpmyadmin.net/downloads/
- https://www.digitalocean.com/community/tutorials/how-to-install-and-secure-phpmyadmin-on-ubuntu
- https://docs.rackspace.com/docs/install-and-configure-phpmyadmin
- https://wiki.archlinux.org/title/PhpMyAdmin
---

# phpmyadmin-setup: Publicly Accessible Phpmyadmin Setup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oDVnDfNT-fcIzFubQLc21tLjJUm2f9pk2FTD8RB-Rjj3mQd1jlmH7cTLFQClobHxnhme5-d86PZwjPG3-ORw-SxEd2h9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：phpmyadmin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Publicly Accessible Phpmyadmin Setup

## PoC

```yaml
id: phpmyadmin-setup

info:
  name: Publicly Accessible Phpmyadmin Setup
  author: sheikhrishad,thevillagehacker
  severity: medium
  description: |-
    Publicly Accessible Phpmyadmin Setup
  tags: phpmyadmin,setup
  created: 2023/10/13

rules:
  r00:
    request:
      method: GET
      path: /phpmyadmin/setup/index.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r0:
    request:
      method: GET
      path: /phpmyadmin/scripts/setup.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r1:
    request:
      method: GET
      path: /_phpmyadmin/scripts/setup.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r2:
    request:
      method: GET
      path: /forum/phpmyadmin/scripts/setup.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r3:
    request:
      method: GET
      path: /php/phpmyadmin/scripts/setup.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r4:
    request:
      method: GET
      path: /typo3/phpmyadmin/scripts/setup.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r5:
    request:
      method: GET
      path: /web/phpmyadmin/scripts/setup.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r6:
    request:
      method: GET
      path: /xampp/phpmyadmin/scripts/setup.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r7:
    request:
      method: GET
      path: /sysadmin/phpMyAdmin/scripts/setup.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r8:
    request:
      method: GET
      path: /phpmyadmin/setup/index.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
  r9:
    request:
      method: GET
      path: /pma/setup/index.php
    expression: |
      response.status == 200  && response.body.ibcontains(b'<title>phpmyadmin setup</title>')
expression: r00() || r0() || r1() || r2() || r3() || r4() || r5() || r6() || r7() || r8() || r9()
```

独立文件：[`pocs/2025/2025_phpmyadmin-setup-publicly-accessible-phpmyadmin-setup.yaml`](../../pocs/2025/2025_phpmyadmin-setup-publicly-accessible-phpmyadmin-setup.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/phpmyadmin-setup.yaml
- https://docs.phpmyadmin.net/en/latest/setup.html
- https://www.digitalocean.com/community/tutorials/how-to-install-and-secure-phpmyadmin-on-ubuntu-20-04
- https://medium.com/meetcyber/when-phpmyadmin-isnt-hidden-anymore-an-exposed-database-panel-a48c85ad8188
- https://stackoverflow.com/questions/2631269/how-to-secure-phpmyadmin
- https://superuser.com/questions/758402/making-phpmyadmin-accessible-over-internet
- https://docs.phpmyadmin.net/en/release_5_1_4/setup.html
- https://www.phpmyadmin.net/downloads/
- https://www.digitalocean.com/community/tutorials/how-to-install-and-secure-phpmyadmin-on-ubuntu
- https://docs.rackspace.com/docs/install-and-configure-phpmyadmin
- https://wiki.archlinux.org/title/PhpMyAdmin
