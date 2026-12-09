---
title: 'smokeping-grapher: SmokePing Latency Page for Network Latency Grapher'
cve: ''
severity: 低危
type: ''
vendor: smokeping
product: smoke ping grapher
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/smokeping-grapher.yaml
biupoc_url: https://poc.biu.life/ti/35jTY2lIyryxk96cw1jiXilPWojrzOh1AqXET6sMPw27iot5hMh-vWfXHrIwYx4q5p0a7RpGDQn1J8S7nZJ2YcQ8CWtEGDSDcat-mkSs
references:
- https://smokeping.ssec.wisc.edu/
- https://noc-prod-smokeping-2.ucsc.edu/
- https://oss.oetiker.ch/smokeping/
- https://smokeping.duckcorp.org/
- https://smokeping.melroy.org/
- https://smokeping.23m.com/
- https://smoky.tube-hosting.com/
- https://smokeping.rdkp.nl/
- https://smokeping.redium.net/
- https://ping.timdream.org/
- http://sp.te.kolo.net/
- https://ipoac.nl/smokeping/
- https://smokeping.as215085.net/
- https://smokeping.azista.net/
- http://smokeping.meerfarbig.net/
---

# smokeping-grapher: SmokePing Latency Page for Network Latency Grapher

> 数据来源：[BiuPoC](https://poc.biu.life/ti/35jTY2lIyryxk96cw1jiXilPWojrzOh1AqXET6sMPw27iot5hMh-vWfXHrIwYx4q5p0a7RpGDQn1J8S7nZJ2YcQ8CWtEGDSDcat-mkSs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：smoke ping grapher
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SmokePing Latency Page is exposed.

## PoC

```yaml
id: smokeping-grapher

info:
  name: SmokePing Latency Page for Network Latency Grapher
  author: DhiyaneshDk
  severity: low
  description: SmokePing Latency Page is exposed.
  reference:
    - https://www.facebook.com/photo/?fbid=620494143454442&set=a.467014098802448
  classification:
    cpe: cpe:2.3:a:smokeping:smokeping:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: smokeping
    product: smokeping
    shodan-query: title:"SmokePing Latency Page for Network Latency Grapher"
  tags: misconfig,smokeping,latency,grapher,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/smokeping/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'SmokePing Latency Page for'

      - type: status
        status:
          - 200
# digest: 490a0046304402200685bece12421c621db389a3e2bd7681dd0d574c020393008ea1a510c1c8617f02205a9762577d277c00e2d4c3ca0286955bfb257eb38dcb99d7de84b15a957ee882:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smokeping-grapher-smokeping-latency-page-for-network-latency-grapher.yaml`](../../pocs/2025/2025_smokeping-grapher-smokeping-latency-page-for-network-latency-grapher.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/smokeping-grapher.yaml
- https://smokeping.ssec.wisc.edu/
- https://noc-prod-smokeping-2.ucsc.edu/
- https://oss.oetiker.ch/smokeping/
- https://smokeping.duckcorp.org/
- https://smokeping.melroy.org/
- https://smokeping.23m.com/
- https://smoky.tube-hosting.com/
- https://smokeping.rdkp.nl/
- https://smokeping.redium.net/
- https://ping.timdream.org/
- http://sp.te.kolo.net/
- https://ipoac.nl/smokeping/
- https://smokeping.as215085.net/
- https://smokeping.azista.net/
- http://smokeping.meerfarbig.net/
