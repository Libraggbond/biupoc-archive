---
title: ThinkCMF-日志文件泄漏
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: ThinkCMF
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R8SHfE8PRvHfcxxiRlcymupDds11wiL-jY0Vcp7Fa4Kb18QuElQIFAduJeeyK9aS7Nft6RkV
references:
- https://www.ddpoc.com/DVB-2021-661.html
---

# ThinkCMF-日志文件泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R8SHfE8PRvHfcxxiRlcymupDds11wiL-jY0Vcp7Fa4Kb18QuElQIFAduJeeyK9aS7Nft6RkV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：ThinkCMF
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ThinkCMF 【漏洞描述】ThinkCMF存在后台日志文件泄漏，在日志文件中包含访问信息，SQL语句执行信息等，日志按日期命名（如18_05_01.log），严重的话可以发现SQL执行的添加帐号信息，包括用户名，两次MD5加密密码，运气好的话密码可以从Cmd5查询，从而登录后台然后导致getshell

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-661.html
