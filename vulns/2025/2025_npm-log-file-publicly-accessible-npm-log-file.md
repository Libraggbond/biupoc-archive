---
title: 'npm-log-file: Publicly accessible NPM Log file'
cve: ''
severity: 低危
type: ''
vendor: npmjs
product: npm log file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/npm-log-file.yaml
biupoc_url: https://poc.biu.life/ti/HvmhlWEm-tWEpiFYzIceLSnS7zbrHM-7ET9iOWaS59qUnRycud6lX1WcGuQoPHrw4ybY0GgiL_LRQd6Uh7X6e1NAj2k
references:
- https://www.acunetix.com/vulnerabilities/web/npm-log-file-publicly-accessible-npm-debug-log/
- https://www.tenable.com/plugins/was/114780
- https://docs.npmjs.com/generating-and-locating-npm-debug.log-files/
- https://docs.npmjs.com/cli/v8/using-npm/logging/
- https://docs.npmjs.com/cli/v9/using-npm/logging
- https://stackoverflow.com/questions/39412424/how-to-see-logs-from-npm-installation
- https://github.com/npm/cli/issues/4466
- https://community.latenode.com/t/where-can-i-find-npm-install-log-files-for-troubleshooting/27373
---

# npm-log-file: Publicly accessible NPM Log file

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HvmhlWEm-tWEpiFYzIceLSnS7zbrHM-7ET9iOWaS59qUnRycud6lX1WcGuQoPHrw4ybY0GgiL_LRQd6Uh7X6e1NAj2k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：npm log file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

NPM log file is exposed to external users.

## PoC

```yaml
id: npm-log-file

info:
  name: Publicly accessible NPM Log file
  author: sheikhrishad,DhiyaneshDk
  severity: low
  description: NPM log file is exposed to external users.
  reference:
    - https://github.com/maurosoria/dirsearch/blob/master/db/dicc.txt
  classification:
    cpe: cpe:2.3:a:npmjs:npm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: npmjs
    product: npm
    shodan-query: html:"npm-debug.log"
  tags: npm,logs,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/npm-debug.log"
      - "{{BaseURL}}/assets/npm-debug.log"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "info it worked if it ends with ok"

      - type: status
        status:
          - 200
# digest: 490a0046304402206b7d7e88fe100e1197f01d09ab2c57988a82ef8dbbe466d3c7ce3462f15b6cd002203280654f24c539afebee95bd0dadbb7331ba3c4e75ac3ef77ba4d804ff23bf28:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_npm-log-file-publicly-accessible-npm-log-file.yaml`](../../pocs/2025/2025_npm-log-file-publicly-accessible-npm-log-file.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/npm-log-file.yaml
- https://www.acunetix.com/vulnerabilities/web/npm-log-file-publicly-accessible-npm-debug-log/
- https://www.tenable.com/plugins/was/114780
- https://docs.npmjs.com/generating-and-locating-npm-debug.log-files/
- https://docs.npmjs.com/cli/v8/using-npm/logging/
- https://docs.npmjs.com/cli/v9/using-npm/logging
- https://stackoverflow.com/questions/39412424/how-to-see-logs-from-npm-installation
- https://github.com/npm/cli/issues/4466
- https://community.latenode.com/t/where-can-i-find-npm-install-log-files-for-troubleshooting/27373
