---
title: 'opentsdb-status: OpenTSDB - Detect'
cve: ''
severity: 低危
type: ''
vendor: opentsdb
product: OpenTSDB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/opentsdb-status.yaml
biupoc_url: https://poc.biu.life/ti/cJZNoaL5hHx8n0AXeRbC3JLVNnIeqgxwj5Rmv4aBqHnR51i3VAISYr7BcLLK8oM4LTnP65bFPodE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/opentsdb-status.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.2
- https://www.scribd.com/document/750003702/nykaa
- https://opentsdb.net/docs/build/html/user_guide/stats.html
- https://github.com/projectdiscovery/nuclei-templates
---

# opentsdb-status: OpenTSDB - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cJZNoaL5hHx8n0AXeRbC3JLVNnIeqgxwj5Rmv4aBqHnR51i3VAISYr7BcLLK8oM4LTnP65bFPodE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：OpenTSDB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OpenTSDB stats exposed which is commonly used in monitoring and observability scenarios where tracking and analyzing the performance of systems, applications, and infrastructure over time is essential.

## PoC

```yaml
id: opentsdb-status

info:
  name: OpenTSDB - Detect
  author: pussycat0x
  severity: low
  description: |
    OpenTSDB stats exposed which is commonly used in monitoring and observability scenarios where tracking and analyzing the performance of systems, applications, and infrastructure over time is essential.
  reference:
    - http://opentsdb.net/
  classification:
    cpe: cpe:2.3:a:opentsdb:opentsdb:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: opentsdb
    product: opentsdb
    shodan-query: http.favicon.hash:407286339
  tags: opentsdb,exposure,logs,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/stats?json"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "tsd.connectionmgr.connections"
          - "tsd.http"
          - "host"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 490a0046304402206503691d88de37963c4f3779aeae8fe77c09da7b40a0c121b5ba2fa04c0f274002207ad3370f7202d4dead6b794d80f241ff1360d113a2bf805d7001ede406ef7cca:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_opentsdb-status-opentsdb-detect.yaml`](../../pocs/2025/2025_opentsdb-status-opentsdb-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/opentsdb-status.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/opentsdb-status.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.2
- https://www.scribd.com/document/750003702/nykaa
- https://opentsdb.net/docs/build/html/user_guide/stats.html
- https://github.com/projectdiscovery/nuclei-templates
