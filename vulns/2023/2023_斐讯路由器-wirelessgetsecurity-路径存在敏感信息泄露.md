---
title: 斐讯路由器 /wirelessGetSecurity 路径存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: FeiXian Router
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DOlMeRgxk5gyUW-oP-E8YOGYi6gJaFNuuRRZmbd5-rnBqOG7_sIrG0A-QEl6vldzmLLoGZLO4henNrtdKRnoasO5QJFK4ZieoKEJeetaJVm9gE_RlJmzPyuxe8Z57A
references:
- https://www.ddpoc.com/DVB-2021-982.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0122367
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0122367
- https://www.tenable.com/security/research/tra-2022-01
- https://es-la.tenable.com/security/research/tra-2022-01
- https://www.clouddefense.ai/cve/2022/CVE-2022-25214
---

# 斐讯路由器 /wirelessGetSecurity 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DOlMeRgxk5gyUW-oP-E8YOGYi6gJaFNuuRRZmbd5-rnBqOG7_sIrG0A-QEl6vldzmLLoGZLO4henNrtdKRnoasO5QJFK4ZieoKEJeetaJVm9gE_RlJmzPyuxe8Z57A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：FeiXian Router
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

斐讯路由器wirelessGetSecurity文件信息泄露，泄露了路由器的明文SSID和明文PSK。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-982.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0122367
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0122367
- https://www.tenable.com/security/research/tra-2022-01
- https://es-la.tenable.com/security/research/tra-2022-01
- https://www.clouddefense.ai/cve/2022/CVE-2022-25214
