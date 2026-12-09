---
title: PowerPMS File.ashx存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: PowerPMS
published: '2025-10-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-lMSjhtRM1L-9NmgNnxhd5xRXESq84b9YPmKe6Nn-vXC9Fex7n4s5S0gT5GVK_wETvMcrQEbnUCmns-sl3mPPgOq
references:
- https://mrxn.net/jswz/powerpms-File-sqli.html
- https://github.com/leyiang12138/-POC-/tree/main/%E6%99%AE%E5%8D%8E%E7%A7%91%E6%8A%80-PowerPMS%20File.ashx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
- https://cn-sec.com/archives/4574965.html
- https://download.csdn.net/blog/column/12280842/153353751
- https://www.ddpoc.com/DVB-2025-10255.html
---

# PowerPMS File.ashx存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-lMSjhtRM1L-9NmgNnxhd5xRXESq84b9YPmKe6Nn-vXC9Fex7n4s5S0gT5GVK_wETvMcrQEbnUCmns-sl3mPPgOq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PowerPMS
- **收录日期**：2025-10-13
- **PoC 状态**：Not yet public

## 描述

PowerPMS系统的GetCreateTableScript功能存在SQL注入漏洞，攻击者可通过构造恶意输入绕过身份验证，直接操纵数据库查询语句，可能导致用户敏感信息泄露（如用户名、密码哈希值）、未授权账户接管或数据库内容篡改，需紧急修补参数化查询或输入过滤机制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/powerpms-File-sqli.html
- https://github.com/leyiang12138/-POC-/tree/main/%E6%99%AE%E5%8D%8E%E7%A7%91%E6%8A%80-PowerPMS%20File.ashx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
- https://cn-sec.com/archives/4574965.html
- https://download.csdn.net/blog/column/12280842/153353751
- https://www.ddpoc.com/DVB-2025-10255.html
