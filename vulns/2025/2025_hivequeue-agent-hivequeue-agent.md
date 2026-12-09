---
title: 'hivequeue-agent: HiveQueue Agent'
cve: ''
severity: 低危
type: ''
vendor: ''
product: hivequeue-agent
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hivequeue-agent.yaml
biupoc_url: https://poc.biu.life/ti/gM_4v2tqr-_LL3pacYTQ9-ic4m8hq78LiQsWMNhQZN__ctOiuEmjobO0yJqm3B6J_qc
references:
- http://www.scienceind.co.kr:8080/
- http://175.200.166.122:8080/
- http://www.scienceind.co.kr:8080/properties
- http://www.scienceind.co.kr:8080/scheduler
- http://comerstone.com/
- http://www.comerstone.com/contact
- http://m.gobizkorea.com/mobile/mobileGoodsDetail.do?goods_no=GS2017110619066&ctgryCode=S1200300130000&upperCode=M1200300000000&goodsNms=HiveQueue-Plus
---

# hivequeue-agent: HiveQueue Agent

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gM_4v2tqr-_LL3pacYTQ9-ic4m8hq78LiQsWMNhQZN__ctOiuEmjobO0yJqm3B6J_qc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：hivequeue-agent
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

HiveQueue Agent is exposed.

## PoC

```yaml
id: hivequeue-agent

info:
  name: HiveQueue Agent
  author: DhiyaneshDk
  severity: low
  description: HiveQueue Agent is exposed.
  reference:
    - https://www.facebook.com/ExWareLabs/photos/a.361854183878462/5555061814557647/
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"HiveQueue"
  tags: misconfig,hivequeue,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/monitoring"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>HiveQueue Agent</title>'

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a0047304502200bcbbf6dd93b3671eb2c9eab0451c7719606aa146cb5b7683e3cf961f92eb3d0022100e9ed7bb7046536b001a67ba7e56a4d3341e366dd34394a0156e1e50a57703b95:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hivequeue-agent-hivequeue-agent.yaml`](../../pocs/2025/2025_hivequeue-agent-hivequeue-agent.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hivequeue-agent.yaml
- http://www.scienceind.co.kr:8080/
- http://175.200.166.122:8080/
- http://www.scienceind.co.kr:8080/properties
- http://www.scienceind.co.kr:8080/scheduler
- http://comerstone.com/
- http://www.comerstone.com/contact
- http://m.gobizkorea.com/mobile/mobileGoodsDetail.do?goods_no=GS2017110619066&ctgryCode=S1200300130000&upperCode=M1200300000000&goodsNms=HiveQueue-Plus
