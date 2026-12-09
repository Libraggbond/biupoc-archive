---
title: 铭飞MCms search SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: mingsoft
product: MCMS
published: '2024-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fd0o73QITwQEPvFgOUi6JPtOPKd6CUk-wPPCJsVAGgkrqvSkPg-aQOUqrup-JndHG3W6tr0tb3H_6EsH
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9ECMS-search%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214033
- https://gitee.com/mingSoft/MCMS/issues/I4W1S9
- https://avd.aliyun.com/detail?id=AVD-2022-25125
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-15490
- https://www.wlaqsys.com/archives/12816
- https://www.ddpoc.com/DVB-2023-4123.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-4954/
---

# 铭飞MCms search SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fd0o73QITwQEPvFgOUi6JPtOPKd6CUk-wPPCJsVAGgkrqvSkPg-aQOUqrup-JndHG3W6tr0tb3H_6EsH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：MCMS
- **收录日期**：2024-05-23
- **PoC 状态**：Not yet public

## 描述

铭飞MCms中存在SQL注入漏洞，此漏洞是由于search.do未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E9%93%AD%E9%A3%9E/%E9%93%AD%E9%A3%9ECMS-search%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214033
- https://gitee.com/mingSoft/MCMS/issues/I4W1S9
- https://avd.aliyun.com/detail?id=AVD-2022-25125
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-15490
- https://www.wlaqsys.com/archives/12816
- https://www.ddpoc.com/DVB-2023-4123.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-4954/
