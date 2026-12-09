---
title: Redis-未授权访问漏洞
cve: ''
severity: 低危
type: 认证绕过/未认证
vendor: redis
product: Redis
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SKQVB4uiuoNz7XFcYv1M6D9mFVU5iRkLEn1P5vi1GIeQmZCHQclJ6MYSFi427zRh-q2H1mQW
references:
- https://www.ddpoc.com/DVB-2021-1388.html
---

# Redis-未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SKQVB4uiuoNz7XFcYv1M6D9mFVU5iRkLEn1P5vi1GIeQmZCHQclJ6MYSFi427zRh-q2H1mQW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Redis
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Redis-未授权访问漏洞【漏洞描述】一、Redis数据会丢失二、攻击者可直接添加账号用于ssh远程登录控制服务器或者植入挖矿的僵尸程序。占用服务器资源。三、会给用户的Redis 运行环境以及 Linux 主机造成安全风险

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1388.html
