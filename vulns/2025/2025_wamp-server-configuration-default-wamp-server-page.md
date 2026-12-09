---
title: 'wamp-server-configuration: default-wamp-server-page'
cve: ''
severity: 中危
type: ''
vendor: ''
product: wamp-server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wamp-server-configuration.yaml
biupoc_url: https://poc.biu.life/ti/-Lx02XlrGYGlk5eNO0JosMUqkr-rpU5GLkqCEkNzb4ZY6lYbTJrOAJnrztdef-u55EftEjDywXqjtGvbi8-40ttK
references:
- http://forum.wampserver.com/read.php?2,70807
- https://webmasters.stackexchange.com/questions/43522/how-to-change-the-www-root-directory-on-wampserver
- https://blog.hsnyc.co/development/how-to-host-your-own-website-using-wamp-server/
- https://stackoverflow.com/questions/21847810/how-do-i-get-default-wamp-page
- https://community.spiceworks.com/t/how-to-change-the-front-end-page-of-wamp/150758
- https://www.smallbizgeek.co.uk/tools/wamp/
- https://wamp.net/docs.php
- https://mythemeshop.com/blog/installing-wamp-server/
- http://forum.wampserver.com/read.php?2,56356
- https://docs.fiorano.com/api/11.0/setting-up-wamp-server-for-windows
---

# wamp-server-configuration: default-wamp-server-page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-Lx02XlrGYGlk5eNO0JosMUqkr-rpU5GLkqCEkNzb4ZY6lYbTJrOAJnrztdef-u55EftEjDywXqjtGvbi8-40ttK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：wamp-server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Wamp default page will expose sensitive configuration and vhosts.

## PoC

```yaml
id: wamp-server-configuration

info:
  name: default-wamp-server-page
  author: pussycat0x
  severity: medium
  description: Wamp default page will expose sensitive configuration and vhosts.
  reference:
    - https://www.exploit-db.com/ghdb/6891.
  metadata:
    max-request: 1
  tags: wamp,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'contains(tolower(body), "wampserver")'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ba1d48ede60c18640be499b2f1d9ec88669601e04c7137e4e78e9a788d215f3f022100bcb283ffeadcb5913342a792e799f8e038e9e0cf51fc7ca6a00a6dffcb18c44f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wamp-server-configuration-default-wamp-server-page.yaml`](../../pocs/2025/2025_wamp-server-configuration-default-wamp-server-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wamp-server-configuration.yaml
- http://forum.wampserver.com/read.php?2,70807
- https://webmasters.stackexchange.com/questions/43522/how-to-change-the-www-root-directory-on-wampserver
- https://blog.hsnyc.co/development/how-to-host-your-own-website-using-wamp-server/
- https://stackoverflow.com/questions/21847810/how-do-i-get-default-wamp-page
- https://community.spiceworks.com/t/how-to-change-the-front-end-page-of-wamp/150758
- https://www.smallbizgeek.co.uk/tools/wamp/
- https://wamp.net/docs.php
- https://mythemeshop.com/blog/installing-wamp-server/
- http://forum.wampserver.com/read.php?2,56356
- https://docs.fiorano.com/api/11.0/setting-up-wamp-server-for-windows
