---
title: 'json-server: Json Server'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Json Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/json-server.yaml
biupoc_url: https://poc.biu.life/ti/BnwO-2KB0UVqXrphpncY4ZlrpkFzoEbuR_BgakVrAQ8UU9r3sjH655DwXg
references:
- https://github.com/typicode/json-server
- https://www.npmjs.com/package/json-server
- https://www.geeksforgeeks.org/node-js/json-server-setup-and-introduction/
- https://dev.to/avinashvagh/json-server-getting-started-4475
- https://www.youtube.com/watch?v=_1kNqAybxW0
- https://medium.com/@kayemgarcia/how-i-used-json-server-to-save-users-input-on-my-web-app-1b8243666669
---

# json-server: Json Server

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BnwO-2KB0UVqXrphpncY4ZlrpkFzoEbuR_BgakVrAQ8UU9r3sjH655DwXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Json Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: json-server

info:
  name: Json Server
  author: DhiyaneshDK
  severity: low
  reference:
    - https://www.exploit-db.com/ghdb/4550
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"JSON Server"
  tags: exposure,devops,tech,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>JSON Server</title>"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100935e724ab52345dbdc96f77bfa2f6f5a6150a17e256a8b87af0fa29cb1595d4b022100fc5ccad6f81e7a77a4df6c0d06ef28ecb23807da74a9c7203e7385537d43ef3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_json-server-json-server.yaml`](../../pocs/2025/2025_json-server-json-server.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/json-server.yaml
- https://github.com/typicode/json-server
- https://www.npmjs.com/package/json-server
- https://www.geeksforgeeks.org/node-js/json-server-setup-and-introduction/
- https://dev.to/avinashvagh/json-server-getting-started-4475
- https://www.youtube.com/watch?v=_1kNqAybxW0
- https://medium.com/@kayemgarcia/how-i-used-json-server-to-save-users-input-on-my-web-app-1b8243666669
