---
title: MDT KNX 管理面板默认口令
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: MDT KNX
published: '2023-06-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5MArGucirTvwEOvliSGwEVFuGeGxbmYG2EeADn4Wq5NkcAyStBX-VAf7C1lgQTD2FbiBwSQYYRCjwi4
references:
- https://gobysec.net/updates#MDT
---

# MDT KNX 管理面板默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5MArGucirTvwEOvliSGwEVFuGeGxbmYG2EeADn4Wq5NkcAyStBX-VAf7C1lgQTD2FbiBwSQYYRCjwi4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：MDT KNX
- **收录日期**：2023-06-08
- **PoC 状态**：Not yet public

## 描述

MDT是一家智能楼宇自动化服务商，基于KNX技术进行产品制造。其旗下产品的KNX-IP Interface/KNX-IP Object Server面板用于访问KNX总线系统中的每个总线设备，这些面板存在默认口令，恶意攻击者可接管目标面板系统。MDT Technologies 公司的 KNX-IP Interface、KNX-IP Object Server管理面板存在默认口令(admin)，恶意攻击者使用该凭据可接管目标web系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#MDT
