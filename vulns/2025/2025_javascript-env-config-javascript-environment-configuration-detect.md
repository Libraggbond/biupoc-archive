---
title: 'javascript-env-config: JavaScript Environment Configuration - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: javascript env config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/javascript-env-config.yaml
biupoc_url: https://poc.biu.life/ti/mAOomfP2uoFM1SbCl2Qhpsne4jKImGKcZxu9rxHLVvLtqiJRrqzpddM-YJikgFNwqaa0pYsCjWdHLKWnPlklqOZ_kNoKJ2QNmBGmS-fPYnyMT5zZ
references:
- https://dev.to/muhdarifrawi/env-variables-for-browser-javascript-228b
- https://stackoverflow.com/questions/52610864/javascript-how-to-detect-environment-on-server-side-pages
- https://github.com/motdotla/dotenv
- https://nodejs.org/learn/command-line/how-to-read-environment-variables-from-nodejs
- https://webpack.js.org/guides/environment-variables/
- https://www.npmjs.com/package/env-var
- https://github.com/node-config/node-config/wiki/Environment-Variables
- https://medium.com/the-node-js-collection/making-your-node-js-work-everywhere-with-environment-variables-2da8cdf6e786
- https://mimo.org/glossary/javascript/environment
- https://github.com/stefanjudis/npm-package-to-env
---

# javascript-env-config: JavaScript Environment Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mAOomfP2uoFM1SbCl2Qhpsne4jKImGKcZxu9rxHLVvLtqiJRrqzpddM-YJikgFNwqaa0pYsCjWdHLKWnPlklqOZ_kNoKJ2QNmBGmS-fPYnyMT5zZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：javascript env config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple common JavaScript environment configuration files were detected.

## PoC

```yaml
id: javascript-env-config

info:
  name: JavaScript Environment Configuration - Detect
  author: pdp,geeknik
  severity: low
  description: Multiple common JavaScript environment configuration files were detected.
  metadata:
    max-request: 6
  tags: javascript,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/env.js"
      - "{{BaseURL}}/env.development.js"
      - "{{BaseURL}}/env.production.js"
      - "{{BaseURL}}/env.test.js"
      - "{{BaseURL}}/env.dev.js"
      - "{{BaseURL}}/env.prod.js"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: dsl
        dsl:
          - "contains(tolower(header), 'content-type: application/javascript')"

      - type: word
        part: body
        words:
          - "module.exports"
          - "const audience"
          - "const domain"
          - "NODE_ENV"
          - "LOG_LEVEL"
          - "TOKEN"
          - "KEY"
          - "PASSWORD"
          - "VERSION"
        condition: or

      - type: word
        part: body
        words:
          - "Bootstrap"
          - "jQuery"
          - "CSS TRANSITION SUPPORT"
          - "is_ad_blocked"
        condition: or
        negative: true
# digest: 4a0a0047304502210098eb16f2196c262fad0cfb0d5ae4afc587b87b1c0d01fded36eb6bd58fbaf4f9022078c73545029bc7d3f45afca5955b4fcab20a3f0df563c1ae68f9059dcacab8b5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_javascript-env-config-javascript-environment-configuration-detect.yaml`](../../pocs/2025/2025_javascript-env-config-javascript-environment-configuration-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/javascript-env-config.yaml
- https://dev.to/muhdarifrawi/env-variables-for-browser-javascript-228b
- https://stackoverflow.com/questions/52610864/javascript-how-to-detect-environment-on-server-side-pages
- https://github.com/motdotla/dotenv
- https://nodejs.org/learn/command-line/how-to-read-environment-variables-from-nodejs
- https://webpack.js.org/guides/environment-variables/
- https://www.npmjs.com/package/env-var
- https://github.com/node-config/node-config/wiki/Environment-Variables
- https://medium.com/the-node-js-collection/making-your-node-js-work-everywhere-with-environment-variables-2da8cdf6e786
- https://mimo.org/glossary/javascript/environment
- https://github.com/stefanjudis/npm-package-to-env
