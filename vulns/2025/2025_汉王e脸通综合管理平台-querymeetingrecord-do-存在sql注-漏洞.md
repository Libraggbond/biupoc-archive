---
title: 汉王e脸通综合管理平台 queryMeetingRecord.do 存在SQL注⼊漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pBeEJrBIhEaVEBcOhGf6mZ0Ra0Dro1q4Nhr-QXlXkZ_IWVn6kojdYIFwXmMa0TbUKwiqtuTUt-_gYtq3o4qVlOxhzt_MpHpEIAbEUSIDAmLEpOibM0FmXILKWolBHboYLqGwGPik
references:
- https://mrxn.net/jswz/hanvon-efacego-queryMeetingRecord-sqli.html
- https://www.ddpoc.com/DVB-2025-9663.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://blog.csdn.net/murphysec/article/details/149058449
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20Check%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1917125480136097794
---

# 汉王e脸通综合管理平台 queryMeetingRecord.do 存在SQL注⼊漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pBeEJrBIhEaVEBcOhGf6mZ0Ra0Dro1q4Nhr-QXlXkZ_IWVn6kojdYIFwXmMa0TbUKwiqtuTUt-_gYtq3o4qVlOxhzt_MpHpEIAbEUSIDAmLEpOibM0FmXILKWolBHboYLqGwGPik) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台的queryMeetingRecord.do接⼝存在SQL注⼊漏洞， 攻击者可通过构造恶 意请求参数（ 如⻔禁相关查询字段）注⼊⾮法SQL指令， 绕过系统安全机制直接操作数据库， 可能 导致敏感数据泄露（ 如⻔禁记录 、⼈员信息） 、数据库权限提升或系统控制 。该漏洞源于未对⽤户输⼊进⾏充分过滤和参数化查询处理。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-queryMeetingRecord-sqli.html
- https://www.ddpoc.com/DVB-2025-9663.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://blog.csdn.net/murphysec/article/details/149058449
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20Check%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1917125480136097794
