---
title: JeecgBoot 积木报表 testConnection JDBC 远程代码执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: jeecg
product: Jeecg
published: '2023-08-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Iy4ZwyXYHdTBZLrswj235rwy-gAjp8gy6DF1oqaLIf2Zz7Oh0a6oVrdogTdSojuHMzknxLyPtHHq1HGQkN2QBsj6pJm1BdBZpS49DnP47DsYPZGo1L7d4A
references: []
---

# JeecgBoot 积木报表 testConnection JDBC 远程代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Iy4ZwyXYHdTBZLrswj235rwy-gAjp8gy6DF1oqaLIf2Zz7Oh0a6oVrdogTdSojuHMzknxLyPtHHq1HGQkN2QBsj6pJm1BdBZpS49DnP47DsYPZGo1L7d4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Jeecg
- **收录日期**：2023-08-17
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 是JeecgBoot社区的一款基于代码生成器的低代码平台，积木报表是其中的低代码报表组件。JeecgBoot 受影响版本中，由于 /jmreport/testConnection API 接口未进行身份验证，并且未对 dbUrl 参数进行限制，攻击者可以发生包含恶意的dbUrl 参数的http 请求进行远程任意命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
