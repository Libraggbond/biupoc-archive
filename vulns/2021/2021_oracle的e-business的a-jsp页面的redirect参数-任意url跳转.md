---
title: Oracle的E-Business的a.jsp页面的redirect参数-任意url跳转
cve: ''
severity: 低危
type: SSRF
vendor: oracle
product: Oracle
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DnzVIj1ul2hl1KHzW8QQgHvfjSzn113_Laz-9H0MKpraWOJcw5y1oY9mEEFcWFCrUGBy5Bm5tUv6PjHPAlRMEXtc7oGRZVhb5uo_lrcuV7ahaoIq4hPMXprY
references:
- https://www.ddpoc.com/DVB-2021-470.html
---

# Oracle的E-Business的a.jsp页面的redirect参数-任意url跳转

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DnzVIj1ul2hl1KHzW8QQgHvfjSzn113_Laz-9H0MKpraWOJcw5y1oY9mEEFcWFCrUGBy5Bm5tUv6PjHPAlRMEXtc7oGRZVhb5uo_lrcuV7ahaoIq4hPMXprY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：SSRF
- **影响产品**：Oracle
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Oracle E-Business Suite 【漏洞描述】 Oracle E-Business Suite以一套整合的技术为您提供市场领先的Oracle 数据库和应用服务器产品。通过与 Oracle Enterprise Manager 10g Grid Control 等 Oracle基础架构管理工具相集成，Oracle E-Business Suite提供企业级的可伸缩性、性能和高可用性，可为任何规模的企业降低总拥有成本。其/OA_HTML/cabo/jsps/a.jsp页面的redirected参数可以输入任意域名，实现任意url跳转。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-470.html
