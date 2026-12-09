---
title: 希捷私人云盘system.System.get_infos接口-泄漏敏感信息
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: 希捷私人云盘
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2PpaZCiquvaNdpNUcL7J4J2GOmalJP6Lzaxe8y-BhAxvIQBAK3SC9VIglKT0QLQUrkP4FcTJe5kRHfwRDGsD2xRMvauXrsQHGrEyanwV0-Q0UYBPzrFT1rA
references:
- https://www.ddpoc.com/DVB-2021-577.html
---

# 希捷私人云盘system.System.get_infos接口-泄漏敏感信息

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2PpaZCiquvaNdpNUcL7J4J2GOmalJP6Lzaxe8y-BhAxvIQBAK3SC9VIglKT0QLQUrkP4FcTJe5kRHfwRDGsD2xRMvauXrsQHGrEyanwV0-Q0UYBPzrFT1rA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：希捷私人云盘
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Seagate Personal Cloud 【漏洞描述】 Seagate PersonalCloud是一种消费级网络连接存储设备（NAS。结果发现，用于管理NAS的Web应用程序受到各种未经身份验证的信息泄露漏洞的影响。设备配置为信任任何CORS源，可通过personalcloud.local域名访问。 因此，任何网站都可以访问此信息。虽然此信息不允许攻击者破坏NAS，但该信息可用于进行更有针对性的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-577.html
