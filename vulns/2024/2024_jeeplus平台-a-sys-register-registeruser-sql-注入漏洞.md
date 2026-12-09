---
title: JeePlus平台 /a/sys/register/registerUser SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: jeeplus
product: JeePlus平台
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fhvqTkn9WgTHs3iTh858IeOKUuz_QHQvf5dEKvy-0U_F7PoJzpN5gVYCrTzeUbSsTYSnQd7xbreIt43mXapSWCdcmdN8eDG1zHYRicM
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pt007/p/11956111.html
- https://cn-sec.com/archives/3152370.html
- https://developer.volcengine.com/articles/7381544957762338866
- https://opc.csdn.net/696df573437a6b40336912d4.html
- https://www.ddpoc.com/DVB-2024-6138.html
- https://avd.aliyun.com/detail?id=AVD-2021-903882
- https://cn-sec.com/archives/2517557.html
- https://github.com/adysec/POC/blob/main/wpoc/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2475203.html
---

# JeePlus平台 /a/sys/register/registerUser SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fhvqTkn9WgTHs3iTh858IeOKUuz_QHQvf5dEKvy-0U_F7PoJzpN5gVYCrTzeUbSsTYSnQd7xbreIt43mXapSWCdcmdN8eDG1zHYRicM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：JeePlus平台
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

JeePlus快速开发平台是一个集成了代码生成器的java快速开发框架。JeePlus快速开发平台a/sys/register/getRegisterCode，mobile参数存在SQL注入漏洞。攻击者可利用漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pt007/p/11956111.html
- https://cn-sec.com/archives/3152370.html
- https://developer.volcengine.com/articles/7381544957762338866
- https://opc.csdn.net/696df573437a6b40336912d4.html
- https://www.ddpoc.com/DVB-2024-6138.html
- https://avd.aliyun.com/detail?id=AVD-2021-903882
- https://cn-sec.com/archives/2517557.html
- https://github.com/adysec/POC/blob/main/wpoc/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2475203.html
