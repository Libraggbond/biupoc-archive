---
title: 'microsoft-exchange-panel: Microsoft Exchange Control Panel'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Microsoft Exchange Control Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/microsoft-exchange-panel.yaml
biupoc_url: https://poc.biu.life/ti/HIZQNP1xj1VB026MJ2JaztbWOgI5s8PvkgUyU_BjSRMSUmvaMItcY8ZU70Gy0ntVpwaV6m_go7hXkNgISCzNyu-O7kQ
references:
- https://learn.microsoft.com/en-us/exchange/exchange-admin-center
- https://learn.microsoft.com/en-us/exchange/architecture/client-access/exchange-admin-center
- https://admin.cloud.microsoft/exchange
- https://admin.exchange.microsoft.com
- https://www.microsoft.com/en-us/microsoft-365/exchange/exchange-online
- https://techcommunity.microsoft.com/blog/exchange/new-url-for-exchange-admin-center-eac-in-exchange-online/4270023
- https://resolve.co.uk/blog/article/the-exchange-control-panel/
- https://knowledge-base.acsupport.cloud/en/knowledge/new-exchange-admin-center-in-exchange-online
- https://www.youtube.com/watch?v=xK2u36vv0w0
- https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-administration
---

# microsoft-exchange-panel: Microsoft Exchange Control Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HIZQNP1xj1VB026MJ2JaztbWOgI5s8PvkgUyU_BjSRMSUmvaMItcY8ZU70Gy0ntVpwaV6m_go7hXkNgISCzNyu-O7kQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Microsoft Exchange Control Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Publicly accessible Microsoft Exchange Server Control Panelfofa: app="Microsoft-Exchange"

## PoC

```yaml
id: microsoft-exchange-panel

info:
  name: Microsoft Exchange Control Panel
  author: r3dg33k
  severity: info
  verified: true
  description: |-
    Publicly accessible Microsoft Exchange Server Control Panel
    fofa: app="Microsoft-Exchange"
  reference:
    - https://docs.microsoft.com/en-us/answers/questions/58814/block-microsoft-exchange-server-2016-exchange-admi.html
  tags: panel,exchange,detect
  created: 2024/01/05

set:
  hostUrl: request.url
rules:
  r0:
    request:
      method: GET
      path: /owa/auth/logon.aspx?replaceCurrent=1&url={{hostUrl}}/ecp
    expression: response.status == 200 && response.body.bcontains(b'Exchange Admin Center')
expression: r0()
```

独立文件：[`pocs/2025/2025_microsoft-exchange-panel-microsoft-exchange-control-panel.yaml`](../../pocs/2025/2025_microsoft-exchange-panel-microsoft-exchange-control-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/microsoft-exchange-panel.yaml
- https://learn.microsoft.com/en-us/exchange/exchange-admin-center
- https://learn.microsoft.com/en-us/exchange/architecture/client-access/exchange-admin-center
- https://admin.cloud.microsoft/exchange
- https://admin.exchange.microsoft.com
- https://www.microsoft.com/en-us/microsoft-365/exchange/exchange-online
- https://techcommunity.microsoft.com/blog/exchange/new-url-for-exchange-admin-center-eac-in-exchange-online/4270023
- https://resolve.co.uk/blog/article/the-exchange-control-panel/
- https://knowledge-base.acsupport.cloud/en/knowledge/new-exchange-admin-center-in-exchange-online
- https://www.youtube.com/watch?v=xK2u36vv0w0
- https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-administration
