---
title: EOVA JDBC 未授权反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: EOVA JDBC
published: '2024-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cSv1gRFONdShVg2C4GRP4vBho8YYrYJUmGijaOA2qQMw8C_5ulqPi-GZhufHup44aR7c6H8MpYHW1K5SIUQf7w
references: []
---

# EOVA JDBC 未授权反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cSv1gRFONdShVg2C4GRP4vBho8YYrYJUmGijaOA2qQMw8C_5ulqPi-GZhufHup44aR7c6H8MpYHW1K5SIUQf7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：EOVA JDBC
- **收录日期**：2024-08-21
- **PoC 状态**：Not yet public

## 描述

EOVA系统中的JDBC模块存在一个未授权访问漏洞，攻击者能够通过特制的POST请求触发反序列化过程。在未经授权的情况下，攻击者可以利用这一过程强制执行数据库连接操作。由于缺乏对输入数据的有效验证，使得攻击者能够远程执行代码或操控数据库连接，导致敏感信息泄露或系统被恶意控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
