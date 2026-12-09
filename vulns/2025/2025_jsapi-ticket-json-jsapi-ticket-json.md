---
title: 'jsapi-ticket-json: JsAPI Ticket Json'
cve: ''
severity: 低危
type: ''
vendor: ''
product: jsapi-ticket-json
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/jsapi-ticket-json.yaml
biupoc_url: https://poc.biu.life/ti/GXRTf44GBzWccWvYcI3Sgh2IQot-OOuFq5pHgkBc2RllVP3dLDjYIy2OhvZDD6ocftlj52kWTw
references:
- https://pentest-tools.com/vulnerabilities-exploits/jsapi-ticket-json_25835
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/files/jsapi-ticket-json.yaml
- https://open.feishu.cn/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/h5_js_sdk/authorization
- https://open.larkoffice.com/document/authentication-management/access-token/authorization
- https://github.com/projectdiscovery/nuclei-templates/commits?after=c8ca6db8f85ac16e025a7956fae45bb683f46afa+34
---

# jsapi-ticket-json: JsAPI Ticket Json

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GXRTf44GBzWccWvYcI3Sgh2IQot-OOuFq5pHgkBc2RllVP3dLDjYIy2OhvZDD6ocftlj52kWTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：jsapi-ticket-json
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

JsAPI Ticket internal file is exposed.

## PoC

```yaml
id: jsapi-ticket-json

info:
  name: JsAPI Ticket Json
  author: DhiyaneshDK
  severity: low
  description: JsAPI Ticket internal file is exposed.
  reference:
    - https://www.exploit-db.com/ghdb/6070
  metadata:
    verified: true
    max-request: 1
    google-query: intitle:"index of" "jsapi_ticket.json"
  tags: exposure,jsapi,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/jsapi_ticket.json"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"expire_time":'
          - '"jsapi_ticket":'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ce44b96c83ffd2fe5c69d1ae96ee3cd323e02cf41d74cb9f998a30ec212d92bb0221009271ccadc9f3b9f603fa15212aa4f51dba1ff43aee484d7179b6f26b9a26dd10:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jsapi-ticket-json-jsapi-ticket-json.yaml`](../../pocs/2025/2025_jsapi-ticket-json-jsapi-ticket-json.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/jsapi-ticket-json.yaml
- https://pentest-tools.com/vulnerabilities-exploits/jsapi-ticket-json_25835
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/files/jsapi-ticket-json.yaml
- https://open.feishu.cn/document/ukTMukTMukTM/uYTM5UjL2ETO14iNxkTN/h5_js_sdk/authorization
- https://open.larkoffice.com/document/authentication-management/access-token/authorization
- https://github.com/projectdiscovery/nuclei-templates/commits?after=c8ca6db8f85ac16e025a7956fae45bb683f46afa+34
