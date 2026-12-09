---
title: 'npm-cli-metrics-json: NPM Anonymous CLI Metrics Json'
cve: ''
severity: 低危
type: ''
vendor: npmjs
product: npm-cli-metrics-json
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/npm-cli-metrics-json.yaml
biupoc_url: https://poc.biu.life/ti/OO98eYxT676E1O3QQ_I4mY2BK3bLgwlH507UD-Lo1buXijAnZ67xqjXS5E3Ij0Di_uXcUJKRJQo8lAIrg7DOKuxJEmrlTw
references:
- https://github.com/zkochan/comparing-node-modules/blob/master/npm-example/_cache/anonymous-cli-metrics.json
- https://s4e.io/tools/npm-anonymous-cli-metrics-json-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/npm-anonymous-cli.yaml
- https://www.sitepoint.com/npm-guide/
- https://docs.npmjs.com/cli/v8/using-npm/config
- https://raw.githubusercontent.com/ayoubfathi/leaky-paths/main/leaky-paths.txt
- https://gist.github.com/kafkaesqu3/8c57abaa78a1f6d5cf0825cdc255389c
---

# npm-cli-metrics-json: NPM Anonymous CLI Metrics Json

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OO98eYxT676E1O3QQ_I4mY2BK3bLgwlH507UD-Lo1buXijAnZ67xqjXS5E3Ij0Di_uXcUJKRJQo8lAIrg7DOKuxJEmrlTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：npm-cli-metrics-json
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

anonymous-cli-metrics.json internal file in NPM is exposed.

## PoC

```yaml
id: npm-cli-metrics-json

info:
  name: NPM Anonymous CLI Metrics Json
  author: DhiyaneshDK
  severity: low
  description: anonymous-cli-metrics.json internal file in NPM is exposed.
  classification:
    cpe: cpe:2.3:a:npmjs:npm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: npmjs
    product: npm
    shodan-query: html:"anonymous-cli-metrics.json"
  tags: npm,devops,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/anonymous-cli-metrics.json"
      - "{{BaseURL}}/.npm/anonymous-cli-metrics.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"metricId"'
          - '"metrics"'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100afee09016ca4fd8d2c6660c7cfe41f2cbd88039be23349a8760caddbe2c8b7d6022069a0c0b7be6e1a416600749b72c2eae85348e93858f84df25084c0b05d8b3870:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_npm-cli-metrics-json-npm-anonymous-cli-metrics-json.yaml`](../../pocs/2025/2025_npm-cli-metrics-json-npm-anonymous-cli-metrics-json.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/npm-cli-metrics-json.yaml
- https://github.com/zkochan/comparing-node-modules/blob/master/npm-example/_cache/anonymous-cli-metrics.json
- https://s4e.io/tools/npm-anonymous-cli-metrics-json-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/npm-anonymous-cli.yaml
- https://www.sitepoint.com/npm-guide/
- https://docs.npmjs.com/cli/v8/using-npm/config
- https://raw.githubusercontent.com/ayoubfathi/leaky-paths/main/leaky-paths.txt
- https://gist.github.com/kafkaesqu3/8c57abaa78a1f6d5cf0825cdc255389c
