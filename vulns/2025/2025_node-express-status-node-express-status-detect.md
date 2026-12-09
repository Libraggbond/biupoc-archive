---
title: 'node-express-status: Node Express Status - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Node Express
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/node-express-status.yaml
biupoc_url: https://poc.biu.life/ti/CnpJPnvNdEXqTehdB0I1moepoObV2md7p8dQpVm8xJ7rPr7qTRKt4W_mzAi42DvvpExEpWQ4L1EDihUJlLERog
references:
- https://github.com/RafalWilinski/express-status-monitor
- https://www.npmjs.com/package/express-status-monitor
- https://projectdiscovery.io/nuclei
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://medium.com/@prakashjaiswal625/unveiling-express-status-monitor-a-crucial-tool-for-application-monitoring-c2782e1981da
- https://javascript.plainenglish.io/add-a-status-monitor-to-an-express-app-with-express-status-monitor-35fd7f36a8e8
---

# node-express-status: Node Express Status - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CnpJPnvNdEXqTehdB0I1moepoObV2md7p8dQpVm8xJ7rPr7qTRKt4W_mzAi42DvvpExEpWQ4L1EDihUJlLERog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Node Express
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Node Express Status is detected.

## PoC

```yaml
id: node-express-status

info:
  name: Node Express Status - Detect
  author: DhiyaneshDk
  severity: low
  description: Node Express Status is detected.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Express Status"
    fofa-query: title="Express Status"
  tags: node,express,misconfig,status,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Express Status"
          - "CPU Usage"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008451eb773776d99c487f064efa467e564b8917544f080a6d5d3dece82e9a7f390220455010160155c5b6a966e9a71ca71daae53dac1e618103561e285e4305162ed6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_node-express-status-node-express-status-detect.yaml`](../../pocs/2025/2025_node-express-status-node-express-status-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/node-express-status.yaml
- https://github.com/RafalWilinski/express-status-monitor
- https://www.npmjs.com/package/express-status-monitor
- https://projectdiscovery.io/nuclei
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://medium.com/@prakashjaiswal625/unveiling-express-status-monitor-a-crucial-tool-for-application-monitoring-c2782e1981da
- https://javascript.plainenglish.io/add-a-status-monitor-to-an-express-app-with-express-status-monitor-35fd7f36a8e8
