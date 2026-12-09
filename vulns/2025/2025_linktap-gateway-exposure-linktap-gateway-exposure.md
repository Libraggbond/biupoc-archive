---
title: 'linktap-gateway-exposure: LinkTap Gateway Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: LinkTap Gateway
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/linktap-gateway-exposure.yaml
biupoc_url: https://poc.biu.life/ti/-wNnZXVNEyj2PMmKdXtNiN-Z0zSNX9uhtikDrZBIKnSRZDuXKnUMnlYbF2uHXhAnG0gimJzYSHzEqBqpG8YX
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/linktap-gateway-exposure.yaml
- https://www.scribd.com/document/750003702/nykaa
---

# linktap-gateway-exposure: LinkTap Gateway Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-wNnZXVNEyj2PMmKdXtNiN-Z0zSNX9uhtikDrZBIKnSRZDuXKnUMnlYbF2uHXhAnG0gimJzYSHzEqBqpG8YX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：LinkTap Gateway
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

LinkTap Gateway is exposed.

## PoC

```yaml
id: linktap-gateway-exposure

info:
  name: LinkTap Gateway Exposure
  author: DhiyaneshDk
  severity: low
  description: LinkTap Gateway is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"LinkTap Gateway"
  tags: misconfig,linktap,iot,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Device infomation'
          - 'Ethernet settings'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022025170f6bbf6d02c94e2f09ba0de2211a169bdc8ad5acf06cef5cef7053cd7917022011de0a0908f6c61718d436372b4424dd25e33dee7c19c08bfd9fbecca0eb4711:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linktap-gateway-exposure-linktap-gateway-exposure.yaml`](../../pocs/2025/2025_linktap-gateway-exposure-linktap-gateway-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/linktap-gateway-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/linktap-gateway-exposure.yaml
- https://www.scribd.com/document/750003702/nykaa
