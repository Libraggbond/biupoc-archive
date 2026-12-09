---
title: GitList searchTree方法远程命令执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: gitlist
product: GitList
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Mj008SyfphfQxZxoIjuEIrQCq2u4Xf9dEMgAShsdNhs3cDTWudkS07qw8Mfl5twTP_eMpzv_5_jummm_-lEU6Kdr0b7r93GG7Rfd
references: []
---

# GitList searchTree方法远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mj008SyfphfQxZxoIjuEIrQCq2u4Xf9dEMgAShsdNhs3cDTWudkS07qw8Mfl5twTP_eMpzv_5_jummm_-lEU6Kdr0b7r93GG7Rfd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：GitList
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

klaussilveira GitList中存在参数注入漏洞。该漏洞是由于escapeshellarg函数对表单参数验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
