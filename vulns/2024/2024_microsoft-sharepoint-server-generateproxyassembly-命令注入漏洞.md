---
title: Microsoft SharePoint Server GenerateProxyAssembly 命令注入漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: microsoft
product: Microsoft SharePoint
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7yHmdmMEg51ybnTpB5R1LiwadMDu6TaNNZAdPwS8CzKVLecZxYgmdeAebhJXaDOcCDzJldcf3UNpF0cglMKdjF16lDfcr_klnp3gQLqACRUtt1fLhsTkQ2mvCow
references: []
---

# Microsoft SharePoint Server GenerateProxyAssembly 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7yHmdmMEg51ybnTpB5R1LiwadMDu6TaNNZAdPwS8CzKVLecZxYgmdeAebhJXaDOcCDzJldcf3UNpF0cglMKdjF16lDfcr_klnp3gQLqACRUtt1fLhsTkQ2mvCow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Microsoft SharePoint
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

Microsoft SharePoint Server存在命令注入漏洞。此漏洞是由于对LobSystem对象提供的proxy命名空间缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
