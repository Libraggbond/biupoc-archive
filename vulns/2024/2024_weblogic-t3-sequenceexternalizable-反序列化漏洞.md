---
title: Weblogic T3 SequenceExternalizable 反序列化漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: oracle
product: Weblogic
published: '2024-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OdYvWhp0O4hVDSxm3BS39x0lmu9l6Rod_daTrNHpXy1-mKrC-ccxTtXCLSSY_Rir0M-PBd6ulls_rDKo8DxuwPE0GnwOXJss62cdnzhD
references:
- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=755240
---

# Weblogic T3 SequenceExternalizable 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OdYvWhp0O4hVDSxm3BS39x0lmu9l6Rod_daTrNHpXy1-mKrC-ccxTtXCLSSY_Rir0M-PBd6ulls_rDKo8DxuwPE0GnwOXJss62cdnzhD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：Weblogic
- **收录日期**：2024-08-03
- **PoC 状态**：Not yet public

## 描述

Weblogic存在反序列化漏洞。该漏洞是由于应用程序在处理copyObject对象数据时未经过充分验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=755240
