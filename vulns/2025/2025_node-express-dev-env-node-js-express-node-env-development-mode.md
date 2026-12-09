---
title: 'node-express-dev-env: Node.js Express NODE_ENV Development Mode'
cve: ''
severity: 中危
type: ''
vendor: ''
product: node express dev env
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/node-express-dev-env.yaml
biupoc_url: https://poc.biu.life/ti/mIMmF61KTDgLua4bICA-fOTxX2_mXrI04kshQBfsPMW2968BzLBjvAQfjz9wIba6UUrqR616oetleCazVOC-MRVtoaHvCl98AWCiK6t46lI
references:
- https://stackoverflow.com/questions/16978256/what-is-node-env-and-how-to-use-it-in-express
- https://www.acunetix.com/vulnerabilities/web/node-js-running-in-development-mode/
- https://github.com/projectdiscovery/nuclei-templates/issues/9654
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/express-development-mode-is-enabled
- https://noncodersuccess.medium.com/node-js-the-difference-between-development-and-production-5ec404716948
- https://www.tenable.com/plugins/was/115007
- https://expressjs.com/en/advanced/best-practice-performance.html
- https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/development_environment
- https://www.geeksforgeeks.org/node-js/what-is-node_env-in-node-js/
- https://blog.alexrusin.com/effortless-environment-management-in-node-and-express/
---

# node-express-dev-env: Node.js Express NODE_ENV Development Mode

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mIMmF61KTDgLua4bICA-fOTxX2_mXrI04kshQBfsPMW2968BzLBjvAQfjz9wIba6UUrqR616oetleCazVOC-MRVtoaHvCl98AWCiK6t46lI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：node express dev env
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Node.js application runs in development mode, which can expose sensitive information, such as source code and secrets, depending on the application.

## PoC

```yaml
id: node-express-dev-env

info:
  name: Node.js Express NODE_ENV Development Mode
  author: FLX
  severity: medium
  description: |
    The Node.js application runs in development mode, which can expose sensitive information, such as source code and secrets, depending on the application.
  reference:
    - https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/express-development-mode-is-enabled/
    - https://www.synopsys.com/blogs/software-security/nodejs-mean-stack-vulnerabilities.html
  classification:
    cwe-id: CWE-209
  metadata:
    verified: true
    max-request: 2
    shodan-query: "X-Powered-By: Express"
  tags: nodejs,express,misconfig,devops,cicd,trace,vuln
flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        internal: true
        dsl:
          - "contains(tolower(all_headers), 'x-powered-by: express')"

  - raw:
      - |
        GET / HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json
        Connection: close

        t

    matchers:
      - type: dsl
        dsl:
          - "status_code==400"
          - "contains(body, 'SyntaxError: Unexpected token')"
          - "contains(tolower(all_headers), 'x-powered-by: express')"
        condition: and
# digest: 4b0a00483046022100f6555d74ecbbbf7702fc50ced0685308baa30344ad26307b7064c0b0168f5671022100b051ac016fa535c0cb1c95110aed07631f611da737f0c7bf1c8db479d9cecba6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_node-express-dev-env-node-js-express-node-env-development-mode.yaml`](../../pocs/2025/2025_node-express-dev-env-node-js-express-node-env-development-mode.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/node-express-dev-env.yaml
- https://stackoverflow.com/questions/16978256/what-is-node-env-and-how-to-use-it-in-express
- https://www.acunetix.com/vulnerabilities/web/node-js-running-in-development-mode/
- https://github.com/projectdiscovery/nuclei-templates/issues/9654
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/express-development-mode-is-enabled
- https://noncodersuccess.medium.com/node-js-the-difference-between-development-and-production-5ec404716948
- https://www.tenable.com/plugins/was/115007
- https://expressjs.com/en/advanced/best-practice-performance.html
- https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/development_environment
- https://www.geeksforgeeks.org/node-js/what-is-node_env-in-node-js/
- https://blog.alexrusin.com/effortless-environment-management-in-node-and-express/
