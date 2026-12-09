---
title: IBM BladeCenter高级管理模块 多个跨站脚本和跨站请求伪造漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM BladeCenter高级管理模块
published: '2009-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/et2u1Y0N5nxiMALwqZie5DiZaOCBCkrpFA6kiazuNM6aONC5Dj0mpTwyxqMmJgi3RXQoRXZmOXIIZ2aLMVA-hwb-EkwXoH9sNSbapidIVYnzYGUATGoigFnPp6-OfUSpieISPBfGILo
references: []
---

# IBM BladeCenter高级管理模块 多个跨站脚本和跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/et2u1Y0N5nxiMALwqZie5DiZaOCBCkrpFA6kiazuNM6aONC5Dj0mpTwyxqMmJgi3RXQoRXZmOXIIZ2aLMVA-hwb-EkwXoH9sNSbapidIVYnzYGUATGoigFnPp6-OfUSpieISPBfGILo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM BladeCenter高级管理模块
- **收录日期**：2009-04-14
- **PoC 状态**：Not yet public

## 描述

IBM BladeCenter是美国IBM公司的系列高性能刀片服务器。 BladeCenter所使用的高级管理模块(AMM)的Web管理接口没有正确地过滤用户所提交的输入和请求。如果用户使用恶意的凭据试图登录的话，AMM会在事件日志页面记录用户所提交的凭据，之后管理员查看事件日志时就会执行所注入的内容。例如，攻击者可以使用以下用户名登录导致注入： JavaScript：>/script< >script src="//l7.fi"< >/script< >script<

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
