---
title: 'unauthenticated-mongo-express: Mongo Express - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: mongo-express_project
product: Mongo Express
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-mongo-express.yaml
biupoc_url: https://poc.biu.life/ti/sAKgENFIbSK3HEz9-JkTRfY69D_IpkRpe6yv_zl0yZ44jbwuUAdlQK2scaOQ4FGl-Knlt6FyqcZOPG9MNoo67qDJg2Z9tHySzQ
references:
- https://www.helpnetsecurity.com/2019/04/26/securing-mongo-express-web-administrative-interfaces/
- https://s4e.io/tools/mongo-express-unauthenticated-access-scanner
- https://www.akto.io/test/mongo-express-unauthenticated-access
- https://github.com/mongo-express/mongo-express
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-mongo-express.yaml
- https://stackoverflow.com/questions/77764269/unauthorized-access-to-mongo-express-using-nginx
- https://greedybucks.medium.com/accessing-unauthenticated-mongodb-database-using-shodan-e62acc4a2922
---

# unauthenticated-mongo-express: Mongo Express - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sAKgENFIbSK3HEz9-JkTRfY69D_IpkRpe6yv_zl0yZ44jbwuUAdlQK2scaOQ4FGl-Knlt6FyqcZOPG9MNoo67qDJg2Z9tHySzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Mongo Express
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Mongo Express was able to be access with no authentication requirements in place.

## PoC

```yaml
id: unauthenticated-mongo-express

info:
  name: Mongo Express - Unauthenticated Access
  author: dhiyaneshDK,b0rn2r00t
  severity: high
  description: Mongo Express was able to be access with no authentication requirements in place.
  reference:
    - https://www.exploit-db.com/ghdb/5684
  classification:
    cpe: cpe:2.3:a:mongo-express_project:mongo-express:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 3
    vendor: mongo-express_project
    product: mongo-express
    shodan-query: title:"Home - Mongo Express"
  tags: mongo,unauth,edb,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/mongo-express/'
      - '{{BaseURL}}/db/admin/system.users'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Home - Mongo Express</title>'
          - '<title>system.users - Mongo Express</title>'
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f15640d2da262480d2d8e325c9b2791e2b3fde38663bf3e702bb12be475884cb0221009e10ac2f9e8b86d59c682d089058fec2b05522d051db93b432d4dfba04febda4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-mongo-express-mongo-express-unauthenticated-access.yaml`](../../pocs/2025/2025_unauthenticated-mongo-express-mongo-express-unauthenticated-access.yaml)


## 参考链接

- https://www.helpnetsecurity.com/2019/04/26/securing-mongo-express-web-administrative-interfaces/
- https://s4e.io/tools/mongo-express-unauthenticated-access-scanner
- https://www.akto.io/test/mongo-express-unauthenticated-access
- https://github.com/mongo-express/mongo-express
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-mongo-express.yaml
- https://stackoverflow.com/questions/77764269/unauthorized-access-to-mongo-express-using-nginx
- https://greedybucks.medium.com/accessing-unauthenticated-mongodb-database-using-shodan-e62acc4a2922
