---
title: 'ngrok-status-page: Ngrok Status Page'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Ngrok Status Page
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ngrok-status-page.yaml
biupoc_url: https://poc.biu.life/ti/_UlzZ9QnZtwqMjq_bVFZ9_MDEFFZ6N113ATnmEXOKDHy_uRt_agi2wHBxAp9ci3SIbjzD2g
references:
- https://status.ngrok.com/
- https://ngrok.com/docs/agent/web-inspection-interface
- https://statusgator.com/services/ngrok
- https://ngrok.com/abuse
- https://dashboard.ngrok.com/
- https://s4e.io/tools/ngrok-status-page-scanner
- https://ngrok.com/docs/agent/cli
---

# ngrok-status-page: Ngrok Status Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_UlzZ9QnZtwqMjq_bVFZ9_MDEFFZ6N113ATnmEXOKDHy_uRt_agi2wHBxAp9ci3SIbjzD2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Ngrok Status Page
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ngrok is a popular platform that provides secure tunnels to localhost, allowing users to expose a local web server to the internet.The Ngrok status page is a web page that provides real-time information about the health and performance of the Ngrok service.

## PoC

```yaml
id: ngrok-status-page

info:
  name: Ngrok Status Page
  author: pussycat0x
  severity: low
  description: |
    Ngrok is a popular platform that provides secure tunnels to localhost, allowing users to expose a local web server to the internet.The Ngrok status page is a web page that provides real-time information about the health and performance of the Ngrok service.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"ngrok"
  tags: ngrok,misconfig,status,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/status'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>ngrok</title>'
          - '<title>ngrok - Status</title>'
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d87503a8dfdd97dc43ab14b50792ef0b3b7b8e9810f1d984649b7425bd9c9b95022100965b59e3d35be9e8004630b74f6f01624c9928d4a6052b2a245e1058c04f07fb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ngrok-status-page-ngrok-status-page.yaml`](../../pocs/2025/2025_ngrok-status-page-ngrok-status-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ngrok-status-page.yaml
- https://status.ngrok.com/
- https://ngrok.com/docs/agent/web-inspection-interface
- https://statusgator.com/services/ngrok
- https://ngrok.com/abuse
- https://dashboard.ngrok.com/
- https://s4e.io/tools/ngrok-status-page-scanner
- https://ngrok.com/docs/agent/cli
