---
title: Laykefu客服系统存在文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: Laykefu
published: '2024-01-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IHqrB9GwsJEX_vyuNCrQ7L8uqmSMCTWXmJI2b5Lukd7E84FuUtx85roZtL0Z6LHmj1_7jZTIjPStZpdmJl47-KgcF4siBQ
references:
- https://www.ddpoc.com/DVB-2024-6009.html
---

# Laykefu客服系统存在文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IHqrB9GwsJEX_vyuNCrQ7L8uqmSMCTWXmJI2b5Lukd7E84FuUtx85roZtL0Z6LHmj1_7jZTIjPStZpdmJl47-KgcF4siBQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：Laykefu
- **收录日期**：2024-01-22
- **PoC 状态**：Not yet public

## 描述

Laykefu客服系统/admin/users/upavatar.html接口处存在文件上传漏洞，而且当请求中Cookie中的”user_name“不为空时即可绕过登录系统后台，未经身份验证的攻击者可利用此问题，上传后门文件，获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6009.html
