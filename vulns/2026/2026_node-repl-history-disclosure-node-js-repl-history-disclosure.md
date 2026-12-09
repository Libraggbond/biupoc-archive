---
title: 'node-repl-history-disclosure: Node.js REPL History Disclosure'
cve: ''
severity: 低危
type: ''
vendor: nodejs
product: Node.js
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/node-repl-history-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/TPAe6lD7jo0sfjcfgyINhzgsWDao2je0m46Mgpkya2jLQhkexoz5kWoNOkVN0ASwe40Vr7pjNS1RbvdrLG1mwSYhDPmT75wTRw
references:
- https://pentest-tools.com/vulnerabilities-exploits/nodejs-repl-history-disclosure_28345
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/node-repl-history-disclosure.yaml
- https://s4e.io/tools/nodejs-repl-history-disclosure-detection-scanner
- https://cloud.projectdiscovery.io/?template=node-repl-history-disclosure
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# node-repl-history-disclosure: Node.js REPL History Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TPAe6lD7jo0sfjcfgyINhzgsWDao2je0m46Mgpkya2jLQhkexoz5kWoNOkVN0ASwe40Vr7pjNS1RbvdrLG1mwSYhDPmT75wTRw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Node.js
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

The Node.js REPL history file (.node_repl_history) was exposed, which had contained a log of commands entered into the Node.js interactive shell.

## PoC

```yaml
id: node-repl-history-disclosure

info:
  name: Node.js REPL History Disclosure
  author: pussycat0x
  severity: low
  description: |
    The Node.js REPL history file (.node_repl_history) was exposed, which had contained a log of commands entered into the Node.js interactive shell.
  reference:
    - https://nodejs.org/api/repl.html#persistent-history
    - https://joshtronic.com/2022/12/18/nodejs-repl-history/
  metadata:
    max-request: 2
    verified: true
    shodan-query: http.html:".node_repl_history"
  tags: exposure,nodejs,history,disclosure,misconfiguration,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.node_repl_history"
      - "{{BaseURL}}/node_repl_history"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(body, "require(",".exit","module.exports","let","process.","console.log(")'
          - 'contains(header, "application/octet-stream")'
        condition: and
# digest: 4b0a00483046022100d10dcc708f1867e47f6c8ee506d48d707954e91e2b90788a66adae441a081354022100cdc04d688698aff01bcdba9ac005220060dbc87b65f00417b9950388e7f338a2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_node-repl-history-disclosure-node-js-repl-history-disclosure.yaml`](../../pocs/2026/2026_node-repl-history-disclosure-node-js-repl-history-disclosure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/nodejs-repl-history-disclosure_28345
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/node-repl-history-disclosure.yaml
- https://s4e.io/tools/nodejs-repl-history-disclosure-detection-scanner
- https://cloud.projectdiscovery.io/?template=node-repl-history-disclosure
- https://github.com/projectdiscovery/nuclei-templates/releases
