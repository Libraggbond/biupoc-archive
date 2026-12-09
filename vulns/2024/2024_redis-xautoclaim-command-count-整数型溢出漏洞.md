---
title: Redis XAUTOCLAIM command COUNT 整数型溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: redis
product: Redis
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KDsOrCNlqBAJdB7hFyZTnT6ipXxxyQAjsM3Gs8pbR7vN-aeG-eJvt-WkqIEJCL3KcxCnbPkT7zg9SDVMsJl3fzD2DmFoLLyYcwWRLRvtqg
references: []
---

# Redis XAUTOCLAIM command COUNT 整数型溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KDsOrCNlqBAJdB7hFyZTnT6ipXxxyQAjsM3Gs8pbR7vN-aeG-eJvt-WkqIEJCL3KcxCnbPkT7zg9SDVMsJl3fzD2DmFoLLyYcwWRLRvtqg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：Redis
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Redis中存在整数型溢出漏洞。该漏洞是由于对XAUTOCLAIM命令中COUNT参数处理不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
