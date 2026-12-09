---
title: 亿赛通 MailMessageLogServices 不安全的反序列化漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: ELOG
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fADigVG9SJza6QFWP4TMsKX_9clkOM6PeRrO1J1X6YG_iEXTmpRODv8Yo7ZmduXYzrz6hqw7_n3owiZ_ZV6sMMlJQvtmU-SsQQEC2qLoBItN1-y82wnmxOQW
references: []
---

# 亿赛通 MailMessageLogServices 不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fADigVG9SJza6QFWP4TMsKX_9clkOM6PeRrO1J1X6YG_iEXTmpRODv8Yo7ZmduXYzrz6hqw7_n3owiZ_ZV6sMMlJQvtmU-SsQQEC2qLoBItN1-y82wnmxOQW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：ELOG
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

亿赛通 XStream 组件中存在不安全的反序列化漏洞。该漏洞是由于MailMessageLogServices接口对用户输入验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
