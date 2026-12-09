---
title: 网康 NS-ASG 安全网关 /protocol/index.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱
vendor: 网康
product: 网康NS-ASG
published: '2024-09-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SI5pthgKk-dyUYzv3drUt_7G13heAj1OHF1SdBbjDHKLIQCojDuog6IW5ghXWTImozaxAcjrcRQJUE1lpzTedXbvHyfsOi-iVV3kf0-AGJ0uBIIR_a4-4w
references: []
---

# 网康 NS-ASG 安全网关 /protocol/index.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SI5pthgKk-dyUYzv3drUt_7G13heAj1OHF1SdBbjDHKLIQCojDuog6IW5ghXWTImozaxAcjrcRQJUE1lpzTedXbvHyfsOi-iVV3kf0-AGJ0uBIIR_a4-4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：网康NS-ASG
- **收录日期**：2024-09-06
- **PoC 状态**：Not yet public

## 描述

网康科技的NS-ASG应用安全网关是一款软硬件一体化的产品，集成了SSL和IPSec,旨在保障业务访问的安全性，适配所有移动终端，提供多种链路均衡和选择技术，支持多种认证方式灵活组合，以及内置短信认证、LDAP令牌、USB KEY等多达13种认证方式。其&nbsp;/protocol/index.php 接口存在一个SQL注入漏洞，未经身份验证的攻击者可以远程发起攻击获取服务器敏感数据，甚至造成更大的危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
