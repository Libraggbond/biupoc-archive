---
title: 致远M3server反序列化RCE漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: 致远M3server
published: '2023-11-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lnglOWI7tHeX4A0imTkcCgHigcg0lyonbPKEHghkeMEptOL5EMozJI2pRm2NZIoYiZEIXxt-kdxrKdtIo9A
references:
- https://www.ddpoc.com/DVB-2023-5569.html
---

# 致远M3server反序列化RCE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lnglOWI7tHeX4A0imTkcCgHigcg0lyonbPKEHghkeMEptOL5EMozJI2pRm2NZIoYiZEIXxt-kdxrKdtIo9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：致远M3server
- **收录日期**：2023-11-24
- **PoC 状态**：Not yet public

## 描述

致远M3 server中mobile_portal接口处发现了fastjson反序列化漏洞，漏洞是通过接口/mobile_portal/api/pns/message/send/batch/6_1sp1将恶意payload存入日志中，然后利用/mobile_portal/api/systemLog/pns/loadLog/app.log接口会将日志中的JSON数据进行反序列化的机制触发Fastjson漏洞,造成反序列化远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5569.html
