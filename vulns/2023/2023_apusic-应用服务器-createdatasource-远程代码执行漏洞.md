---
title: Apusic 应用服务器 createDataSource 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 金蝶
product: Apusic应用服务器
published: '2023-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/975t768cBmJoppJegRr8t8QSCCB3pUKK9DfMtcJPxf_B48LSD44Z_ynG5oaVxtRJrPn1jSSzT411SJqzMxRKIgT4Y0XkozJd9SQ-7DwXDfuMBHb8aB3tDsKnaQ
references:
- https://gobysec.net/updates#Apusic
---

# Apusic 应用服务器 createDataSource 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/975t768cBmJoppJegRr8t8QSCCB3pUKK9DfMtcJPxf_B48LSD44Z_ynG5oaVxtRJrPn1jSSzT411SJqzMxRKIgT4Y0XkozJd9SQ-7DwXDfuMBHb8aB3tDsKnaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：Apusic应用服务器
- **收录日期**：2023-12-20
- **PoC 状态**：Not yet public

## 描述

金蝶 Apusic 应用服务器（Apusic Application Server，AAS）是一款标准、安全、高效、集成并具丰富功能的企业级应用服务器软件，全面支持 JakartaEE 8/9的技术规范，提供满足该规范的 Web 容器、 EJB 容器以及 WebService 容器等，支持 Websocket 1.1、Servlet4.0、HTTP 2.0等最新的技术规范，为企业级应用的便捷开发、灵活部署、可靠运行、高效管控以及快速集成等提供关键支撑。金蝶 Apusic 应用服务器（Apusic Application Server，AAS）存在代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Apusic
