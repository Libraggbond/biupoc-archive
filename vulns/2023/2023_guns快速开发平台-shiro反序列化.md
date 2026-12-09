---
title: Guns快速开发平台 Shiro反序列化
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: apache
product: Guns
published: '2023-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0XMpntpp_4UKPt8aHWUznhGmLRDIKRJ7rXhZ_EudgRZmbtzExVZ2G_8uR2jgR0d_e_8-SdxIS83wT6RiVmOKePFu1A
references:
- https://www.ddpoc.com/DVB-2023-5724.html
---

# Guns快速开发平台 Shiro反序列化

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0XMpntpp_4UKPt8aHWUznhGmLRDIKRJ7rXhZ_EudgRZmbtzExVZ2G_8uR2jgR0d_e_8-SdxIS83wT6RiVmOKePFu1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：Guns
- **收录日期**：2023-12-12
- **PoC 状态**：Not yet public

## 描述

Guns是一个现代化的 Java 应用开发框架，基于主流技术Spring Boot 2 +，Guns的核心理念是提高开发人员开发效率，降低企业信息化系统的开发成本。 Guns v5.1 及之前的版本存在 shiro反序列化漏洞，该漏洞源于软件存在硬编码的 shiro-key，攻击者可利用该 key生成恶意的序列化数据，在服务器上执行任意代码，执行系统命令、或打入内存马等，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5724.html
