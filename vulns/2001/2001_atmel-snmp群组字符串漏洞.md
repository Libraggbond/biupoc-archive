---
title: Atmel SNMP群组字符串漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Atmel
published: '2001-07-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S3mEL0HpCdw-6QCmj_KxwpC17rXZZtpp1kfYrgtZsodTMPOSBMeQbWqVkEy-GkbY9mRNpt63P3LdaQ
references:
- https://stack.chaitin.com/vuldb/detail/b08e4888-798c-43c4-a2d0-4e1327a366e2
---

# Atmel SNMP群组字符串漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S3mEL0HpCdw-6QCmj_KxwpC17rXZZtpp1kfYrgtZsodTMPOSBMeQbWqVkEy-GkbY9mRNpt63P3LdaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Atmel
- **收录日期**：2001-07-21
- **PoC 状态**：Not yet public

## 描述

Atmel 802.11b VNET-B Access Point 1.3及其之前版本的SNMP service，如在Netgear ME102和Linksys WAP11中使用时，会接收任意带有改进MIB请求的群组字符串，远程攻击者可以利用该漏洞获取敏感信息如WEP密钥，并且可以导致服务拒绝或网络访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b08e4888-798c-43c4-a2d0-4e1327a366e2
