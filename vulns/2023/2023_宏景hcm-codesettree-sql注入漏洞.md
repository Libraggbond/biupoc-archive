---
title: 宏景HCM codesettree SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景HCM
published: '2023-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OXvjXZvRxqmer4yf-GCh71QYwxM469j25hoJqunaJ8SMDgETS1Pizk68GuRAaVxRPJxVqYRgRE8m5RB45_M6HA
references:
- https://www.ddpoc.com/DVB-2023-4321.html
---

# 宏景HCM codesettree SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OXvjXZvRxqmer4yf-GCh71QYwxM469j25hoJqunaJ8SMDgETS1Pizk68GuRAaVxRPJxVqYRgRE8m5RB45_M6HA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景HCM
- **收录日期**：2023-05-15
- **PoC 状态**：Not yet public

## 描述

宏景人力资源管理系统是一款由宏景软件研发的系统。由于系统未对用户的输入进行合理的处理，导致该系统存在SQL注入漏洞。未经身份验证的攻击者可利用该漏洞获取数据库敏感信息，进而登录后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4321.html
