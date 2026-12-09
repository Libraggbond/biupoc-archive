---
title: 用友 YonBIP ServiceDispatcher 远程代码执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: YonBIP ServiceDispatcher
published: '2024-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BLnTS_4GzMePfN5HvUhw_lc4jhKP0f_AQWxDUwxx_9K_759ZsP0cE5ZdQficl-vhsQMSQyUFCX7SeKMHMVx_LO3k8R4Bs7t8i92OwvZ19FOAMn4
references: []
---

# 用友 YonBIP ServiceDispatcher 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BLnTS_4GzMePfN5HvUhw_lc4jhKP0f_AQWxDUwxx_9K_759ZsP0cE5ZdQficl-vhsQMSQyUFCX7SeKMHMVx_LO3k8R4Bs7t8i92OwvZ19FOAMn4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：YonBIP ServiceDispatcher
- **收录日期**：2024-01-25
- **PoC 状态**：Not yet public

## 描述

用友YonBIP ServiceDispatcher 存在反序列化漏洞，攻击者通过ServiceDispatcher接口发送恶意数据包，利用反序列化数据包，达到命令执行的效果，导致系统被攻击与控制

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
