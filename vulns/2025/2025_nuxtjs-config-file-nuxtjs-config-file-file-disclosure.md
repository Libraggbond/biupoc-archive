---
title: 'nuxtjs-config-file: Nuxtjs Config File - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: nuxtjs-config-file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/nuxtjs-config-file.yaml
biupoc_url: https://poc.biu.life/ti/CdO2DmFvsPgYByBDSPTqkwrZI_LfDMEUJfKBDh0spDWeZOa__Iqpw-kGOMbI4Fc0t2fpl99hbARoW5khhXwD8eNuMVo
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://www.acunetix.com/vulnerabilities/web/arbitrary-file-read-on-nuxt-js-development-server/
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/vulnerabilities/nuxt
- https://s4e.io/tools/nuxt-js-arbitrary-file-read-detection-scanner
---

# nuxtjs-config-file: Nuxtjs Config File - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CdO2DmFvsPgYByBDSPTqkwrZI_LfDMEUJfKBDh0spDWeZOa__Iqpw-kGOMbI4Fc0t2fpl99hbARoW5khhXwD8eNuMVo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：nuxtjs-config-file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Nuxtjs Config file is exposed.

## PoC

```yaml
id: nuxtjs-config-file

info:
  name: Nuxtjs Config File - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Nuxtjs Config file is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"nuxt.config.ts"
  tags: exposure,files,nuxtjs,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/nuxt.config.js'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'export default {'
          - 'buildModules: ['
        condition: and
        case-insensitive: true

      - type: word
        part: content_type
        words:
          - 'application/javascript'
# digest: 4a0a0047304502200dfde8fad46e2cbc2f1173881e5b6ed3d770bfc408b708696e4b3253d2d46a46022100ba8dbb40f260e75db1d89637e82ed24f84a7047bb7a0b06e286a5bde58c8f1f5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nuxtjs-config-file-nuxtjs-config-file-file-disclosure.yaml`](../../pocs/2025/2025_nuxtjs-config-file-nuxtjs-config-file-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/nuxtjs-config-file.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://www.acunetix.com/vulnerabilities/web/arbitrary-file-read-on-nuxt-js-development-server/
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/vulnerabilities/nuxt
- https://s4e.io/tools/nuxt-js-arbitrary-file-read-detection-scanner
