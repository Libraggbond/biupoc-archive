---
title: 'zoneminder-system-log: ZoneMinder System Log - Detect'
cve: ''
severity: 低危
type: ''
vendor: zoneminder
product: ZoneMinder
published: '2026-07-31'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/zoneminder-system-log.yaml
biupoc_url: https://poc.biu.life/ti/t7e6rQYFQM_Dwt2ML1m5t7xHpneugjI8rTTD1vGsexIbRh-03O3MfU6d_2Yxz2tq2o31HYutJLy5PGZ4629kpAbjYipu
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/zoneminder-system-log.yaml
---

# zoneminder-system-log: ZoneMinder System Log - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t7e6rQYFQM_Dwt2ML1m5t7xHpneugjI8rTTD1vGsexIbRh-03O3MfU6d_2Yxz2tq2o31HYutJLy5PGZ4629kpAbjYipu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ZoneMinder
- **收录日期**：2026-07-31
- **PoC 状态**：Public

## 描述

ZoneMinder system log file exposed.

## PoC

```yaml
id: zoneminder-system-log

info:
  name: ZoneMinder System Log - Detect
  author: pussycat0x
  severity: low
  description: |
    ZoneMinder system log file exposed.
  reference:
    - https://www.exploit-db.com/ghdb/6926
  classification:
    cpe: cpe:2.3:a:zoneminder:zoneminder:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
  tags: logs,zoneminder,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/?view=log"
      - "{{BaseURL}}/zm/?view=log"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>ZM - System Log</title>"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a0adbc42b2957f22f72c7f38eb2bdf2420e9426274847274d332bc484ced6eb00220526daaa34dbcaf106217c63cd939de0290537ba5954156c20c392ef2ba80a013:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_zoneminder-system-log-zoneminder-system-log-detect.yaml`](../../pocs/2026/2026_zoneminder-system-log-zoneminder-system-log-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/zoneminder-system-log.yaml
