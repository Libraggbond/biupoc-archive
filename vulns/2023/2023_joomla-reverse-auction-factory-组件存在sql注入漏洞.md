---
title: Joomla Reverse Auction Factory 组件存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: joomla
product: Joomla
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Zlxrf8C8fBO98wBvmU44PWKutn-rdq90U5yQvQKG9HKJsGA9VhNWHf3dfQpmfFlScOrgUjRm-5LrM5kGfUU98MpgieNAFjOq_ya0kRmMBS1k32Fyvw
references:
- https://www.exploit-db.com/exploits/45475
- https://qkl.seebug.org/vuldb/ssvid-97623
- https://www.cve.org/CVERecord?id=CVE-2018-17376
- https://www.thesmartscanner.com/vulnerability-list/joomla-component-reverse-auction-factory-4-3-8-sqli
- https://osv.dev/vulnerability/CVE-2018-17376
- https://cve.reconshell.com/cve?vendor=thephpfactory&product=reverse_auction_factory
---

# Joomla Reverse Auction Factory 组件存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zlxrf8C8fBO98wBvmU44PWKutn-rdq90U5yQvQKG9HKJsGA9VhNWHf3dfQpmfFlScOrgUjRm-5LrM5kGfUU98MpgieNAFjOq_ya0kRmMBS1k32Fyvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Joomla
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Joomla! 组件Reverse Auction Factory 4.3.8版本filter_order_Dir参数存在SQL注入漏洞，攻击者可以利用此漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/45475
- https://qkl.seebug.org/vuldb/ssvid-97623
- https://www.cve.org/CVERecord?id=CVE-2018-17376
- https://www.thesmartscanner.com/vulnerability-list/joomla-component-reverse-auction-factory-4-3-8-sqli
- https://osv.dev/vulnerability/CVE-2018-17376
- https://cve.reconshell.com/cve?vendor=thephpfactory&product=reverse_auction_factory
