---
title: Jeeplus SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeeplus
product: JeePlus
published: '2022-11-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IlpTaGgQOPiN9yqcQ4SLjmqLlyh070RfKpU-cO8SCI10ql5t3o1IeArgI7a9Okc_
references:
- https://github.com/adysec/POC/blob/main/wpoc/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6137.html
- https://opc.csdn.net/696df573437a6b40336912d4.html
- https://avd.aliyun.com/detail?id=AVD-2021-903882
- https://cn-sec.com/archives/2997806.html
- https://cn-sec.com/archives/3152370.html
- https://cn-sec.com/archives/2475203.html
- https://cn-sec.com/archives/2470508.html
- https://cn-sec.com/archives/2517557.html
- https://cn-sec.com/archives/4776205.html
- https://cn-sec.com/archives/2511293.html
---

# Jeeplus SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IlpTaGgQOPiN9yqcQ4SLjmqLlyh070RfKpU-cO8SCI10ql5t3o1IeArgI7a9Okc_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JeePlus
- **收录日期**：2022-11-25
- **PoC 状态**：Not yet public

## 描述

JeePlus是一款基于代码生成器的JAVA快速开发平台一个java快速开发框架，可以帮助解决java项目中80%的重复工作。Jeeplus存在SQL注入漏洞，攻击者可利用该漏洞访问数据库敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6137.html
- https://opc.csdn.net/696df573437a6b40336912d4.html
- https://avd.aliyun.com/detail?id=AVD-2021-903882
- https://cn-sec.com/archives/2997806.html
- https://cn-sec.com/archives/3152370.html
- https://cn-sec.com/archives/2475203.html
- https://cn-sec.com/archives/2470508.html
- https://cn-sec.com/archives/2517557.html
- https://cn-sec.com/archives/4776205.html
- https://cn-sec.com/archives/2511293.html
