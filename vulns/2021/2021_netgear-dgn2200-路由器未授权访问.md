---
title: netgear DGN2200 路由器未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: netgear
product: netgear DGN2200
published: '2021-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NC01j2QCPJvwtDGECf0-fCbcLNYdvuTRH2V_l53-d0yFrZiYZHhqSoYGIJS5KgpYEMSozaEc0rCKsvpt0-mbAd4OpQ
references:
- https://www.ddpoc.com/DVB-2021-3146.html
---

# netgear DGN2200 路由器未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NC01j2QCPJvwtDGECf0-fCbcLNYdvuTRH2V_l53-d0yFrZiYZHhqSoYGIJS5KgpYEMSozaEc0rCKsvpt0-mbAd4OpQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：netgear DGN2200
- **收录日期**：2021-12-20
- **PoC 状态**：Not yet public

## 描述

如果页面包含“.jpg”、“.gif”或“ess_”子字符串，则NETGEARDGN2200v1路由器无需验证，但与整个URL匹配。因此，通过在GET变量中添加相关子字符串（例如“？.gif”），可以访问设备上的任何页面，包括那些需要身份验证的页面。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3146.html
