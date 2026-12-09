---
title: 'mysql-empty-password: MySQL - Empty Password'
cve: ''
severity: 高危
type: ''
vendor: oracle
product: mysql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/mysql/mysql-empty-password.yaml
biupoc_url: https://poc.biu.life/ti/L4qTOBF98yiv-xePeI9pNfB5VPQhHaom-h6ENiz0_A7aXOAP_AH7Yz7Whhq-Y_eZiIT_5Rf6FUTGdyuj
references:
- https://nmap.org/nsedoc/scripts/mysql-empty-password.html
- https://github.com/nmap/nmap/blob/master/scripts/mysql-empty-password.nse
- https://linuxconfig.org/mysql-allow-empty-password
- https://dev.mysql.com/doc/en/default-privileges.html
- https://www.oreilly.com/library/view/nmap-6-network/9781849517485/ch05s05.html
- https://s4e.io/tools/mysql-empty-pass
- https://serverfault.com/questions/103412/how-to-change-my-mysql-root-password-back-to-empty
- https://www.infosecmatter.com/nmap-nse-library/?nse=mysql-empty-password
- https://subscription.packtpub.com/book/security/9781786467454/5/ch05lvl1sec73/finding-root-accounts-with-an-empty-password-in-mysql-servers
- https://www.reddit.com/r/nmap/comments/1acyz58/somethings_going_wrong_with/
---

# mysql-empty-password: MySQL - Empty Password

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L4qTOBF98yiv-xePeI9pNfB5VPQhHaom-h6ENiz0_A7aXOAP_AH7Yz7Whhq-Y_eZiIT_5Rf6FUTGdyuj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mysql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for MySQL servers with an empty password for root or anonymous.

## PoC

```yaml
id: mysql-empty-password

info:
  name: MySQL - Empty Password
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for MySQL servers with an empty password for root or anonymous.
  metadata:
    max-request: 3
    shodan-query: "port:3306"
  tags: js,mssql,network,vuln

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      var m = require("nuclei/mysql");
      var c = m.MySQLClient();
      c.Connect(Host,Port,User,Pass)

    args:
      Host: "{{Host}}"
      Port: "3306"
      User: "{{username}}"
      Pass: " "

    payloads:
      usernames:
        - root
        - anonymous

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - "response == true"
          - "success == true"
        condition: and
# digest: 4b0a00483046022100ffde3950ba1b9335bfb4cfb44b44f082d1c747c678f4a3a2cf89c4f768f80211022100a3cba06b1854c9917c475f8e9b4908a595c1cf4b2cd00a7eee0349c1c37d0f91:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mysql-empty-password-mysql-empty-password.yaml`](../../pocs/2025/2025_mysql-empty-password-mysql-empty-password.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/mysql/mysql-empty-password.yaml
- https://nmap.org/nsedoc/scripts/mysql-empty-password.html
- https://github.com/nmap/nmap/blob/master/scripts/mysql-empty-password.nse
- https://linuxconfig.org/mysql-allow-empty-password
- https://dev.mysql.com/doc/en/default-privileges.html
- https://www.oreilly.com/library/view/nmap-6-network/9781849517485/ch05s05.html
- https://s4e.io/tools/mysql-empty-pass
- https://serverfault.com/questions/103412/how-to-change-my-mysql-root-password-back-to-empty
- https://www.infosecmatter.com/nmap-nse-library/?nse=mysql-empty-password
- https://subscription.packtpub.com/book/security/9781786467454/5/ch05lvl1sec73/finding-root-accounts-with-an-empty-password-in-mysql-servers
- https://www.reddit.com/r/nmap/comments/1acyz58/somethings_going_wrong_with/
