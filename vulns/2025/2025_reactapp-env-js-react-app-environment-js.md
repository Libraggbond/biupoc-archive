---
title: 'reactapp-env-js: React App Environment Js'
cve: ''
severity: ''
type: ''
vendor: ''
product: reactapp
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/reactapp-env-js.yaml
biupoc_url: https://poc.biu.life/ti/OKWRRrvAI2Uqau9akF5Un5m5IXV_PY6lyQZhbyrBW2JiPPZ4-0_9T6Z5GzMCjLEsakNP7W6sczH3zwzr4zXS
references:
- https://create-react-app.dev/docs/adding-custom-environment-variables/
- https://www.npmjs.com/package/react-app-env
- https://blog.risingstack.com/create-react-app-runtime-env-cra/
- https://nuclei-templates.com/vulnerability/dast/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.0
- https://stackoverflow.com/questions/49579028/adding-an-env-file-to-a-react-project
- https://medium.com/@bhairabpatra.iitd/env-file-in-react-js-09d11dc77924
- https://dev.to/naveens16/mastering-env-files-in-react-a-beginners-guide-to-secure-configuration-1cdk
---

# reactapp-env-js: React App Environment Js

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OKWRRrvAI2Uqau9akF5Un5m5IXV_PY6lyQZhbyrBW2JiPPZ4-0_9T6Z5GzMCjLEsakNP7W6sczH3zwzr4zXS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：reactapp
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: reactapp-env-js

info:
  name: React App Environment Js
  author: random-robbie,rinolock
  severity: unknown
  metadata:
    verified: true
    max-request: 4
    github-query: "REACT_APP_"
  tags: react,exposure,config,js,javascript,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/env.js"
      - "{{BaseURL}}/config.js"
      - "{{BaseURL}}/config/env.js"
      - "{{BaseURL}}/config/runtime-env.js"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "REACT_APP_"

      - type: word
        part: header
        words:
          - "application/octet-stream"
          - "application/javascript"
          - "text/plain"
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a0048304602210088ec304914d1e231abfb4c4568da9db3e64e3cab9184bc3d969ac6df676bc77402210080b7068a49587b375d030b400f5ddd23f7a434b378900124d862c737d932c516:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_reactapp-env-js-react-app-environment-js.yaml`](../../pocs/2025/2025_reactapp-env-js-react-app-environment-js.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/reactapp-env-js.yaml
- https://create-react-app.dev/docs/adding-custom-environment-variables/
- https://www.npmjs.com/package/react-app-env
- https://blog.risingstack.com/create-react-app-runtime-env-cra/
- https://nuclei-templates.com/vulnerability/dast/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.0
- https://stackoverflow.com/questions/49579028/adding-an-env-file-to-a-react-project
- https://medium.com/@bhairabpatra.iitd/env-file-in-react-js-09d11dc77924
- https://dev.to/naveens16/mastering-env-files-in-react-a-beginners-guide-to-secure-configuration-1cdk
