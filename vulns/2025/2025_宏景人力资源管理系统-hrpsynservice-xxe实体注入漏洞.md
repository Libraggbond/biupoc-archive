---
title: 宏景人力资源管理系统 HrpSynService XXE实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 宏景
product: 宏景人力资源管理系统
published: '2025-06-09 15:31:45'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-QizkkEBQnGegsGSJsdnae8nne_cWiU2N-P1H32Z9xq5HcHchswS_nnvod5gCjWI5jANuvtlXEIe7p4Oy0w_-lh3xUWgTa2viXRj7YnxYYRhOYCAA4AKN4CfWwCb
references:
- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://mrxn.net/jswz/hjsoft-HrChangeInfoService-sqli.html
---

# 宏景人力资源管理系统 HrpSynService XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-QizkkEBQnGegsGSJsdnae8nne_cWiU2N-P1H32Z9xq5HcHchswS_nnvod5gCjWI5jANuvtlXEIe7p4Oy0w_-lh3xUWgTa2viXRj7YnxYYRhOYCAA4AKN4CfWwCb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：宏景人力资源管理系统
- **收录日期**：2025-06-09 15:31:45
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://mrxn.net/jswz/hjsoft-HrChangeInfoService-sqli.html
