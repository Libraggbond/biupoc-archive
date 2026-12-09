---
title: 'karma-config-js: Karma Configuration File - Detect'
cve: ''
severity: 中危
type: ''
vendor: karma_project
product: karma-config-js
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/karma-config-js.yaml
biupoc_url: https://poc.biu.life/ti/o1MjwGo9LF55XupnHJzD0now4UbY_mUCXG5CVXIPIJjWx00IZIi_aBe9iJP-X1R7k2U74qPcHynROB-Nnb_WIfCgCAo
references:
- http://karma-runner.github.io/6.4/config/configuration-file.html
- https://karma-runner.github.io/0.8/config/configuration-file.html
- https://s4e.io/tools/karma-config-exposure-scanner
- https://github.com/JS-DevTools/karma-config
- https://www.jetbrains.com/help/webstorm/run-debug-configuration-karma.html
- https://github.com/karma-runner/karma
- https://angular.dev/guide/testing/karma
---

# karma-config-js: Karma Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o1MjwGo9LF55XupnHJzD0now4UbY_mUCXG5CVXIPIJjWx00IZIi_aBe9iJP-X1R7k2U74qPcHynROB-Nnb_WIfCgCAo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：karma-config-js
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Karma configuration file was detected.

## PoC

```yaml
id: karma-config-js

info:
  name: Karma Configuration File - Detect
  author: DhiyaneshDk
  severity: medium
  description: Karma configuration file was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:karma_project:karma:*:*:*:*:node.js:*:*:*
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"karma.conf.js"
    product: karma
    vendor: karma_project
  tags: config,exposure,devops,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.config/karma.conf.js"
      - "{{BaseURL}}/karma.conf.js"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "// Karma configuration"
          - "module.exports"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ed90c6d48f08f66956141f444ffc0c65409c110a4e6af4a508323794b102d08d02202a12fea3e9aeebf532aa5b2d31c86935c8fee790908f617a8d72cf6db164afdb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_karma-config-js-karma-configuration-file-detect.yaml`](../../pocs/2025/2025_karma-config-js-karma-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/karma-config-js.yaml
- http://karma-runner.github.io/6.4/config/configuration-file.html
- https://karma-runner.github.io/0.8/config/configuration-file.html
- https://s4e.io/tools/karma-config-exposure-scanner
- https://github.com/JS-DevTools/karma-config
- https://www.jetbrains.com/help/webstorm/run-debug-configuration-karma.html
- https://github.com/karma-runner/karma
- https://angular.dev/guide/testing/karma
