---
title: Vim Retab 整数型溢出漏洞
cve: ''
severity: 中危
type: Overflow
vendor: ''
product: Vim Retab
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ElnU4Jr1aeO05XUMq0jbYqJDfv288GqRjdgySWi8Ki4i2miiFhFeV3EnheFtjIfrCy1jcwSEpCSRpQ
references:
- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=720830
---

# Vim Retab 整数型溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ElnU4Jr1aeO05XUMq0jbYqJDfv288GqRjdgySWi8Ki4i2miiFhFeV3EnheFtjIfrCy1jcwSEpCSRpQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Overflow
- **影响产品**：Vim Retab
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Vim retab命令中存在整数型溢出漏洞。此漏洞是由于缺少对缓冲区索引的验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=720830
