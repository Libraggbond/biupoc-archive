---
title: 索贝 /sobey-mchEditor/mch/AIInt/AITaskBack XML 外部实体注入漏洞
cve: ''
severity: 高危
type: HW-2025,XML外部实体注入
vendor: 索贝
product: 索贝
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qfuZatc8rHpE-cbzk1AN_0X0cSD9eh8vVjS96in_AcA0NI3JlerXkzL7ijEQYqWiJfg-71WXbG8pa-oKYc9-XuK55sfrsn8Ql52PgzIsZaszc35h-3Ol52d9VTCqt3n2ug
references:
- https://mrxn.net/jswz/sobey-AIInt-AITaskBack-xxe.html
---

# 索贝 /sobey-mchEditor/mch/AIInt/AITaskBack XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qfuZatc8rHpE-cbzk1AN_0X0cSD9eh8vVjS96in_AcA0NI3JlerXkzL7ijEQYqWiJfg-71WXbG8pa-oKYc9-XuK55sfrsn8Ql52PgzIsZaszc35h-3Ol52d9VTCqt3n2ug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2025,XML外部实体注入
- **影响产品**：索贝
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

索贝 /sobey-mchEditor/mch/AIInt/AITaskBack 接口存在XML外部实体注入（XXE）漏洞。攻击者可以通过构造恶意的XML数据包，利用该漏洞读取服务器上的敏感文件或发起其他恶意操作，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-AIInt-AITaskBack-xxe.html
