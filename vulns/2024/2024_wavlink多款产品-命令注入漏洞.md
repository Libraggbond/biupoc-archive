---
title: WAVLINK多款产品 命令注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: wavlink
product: WAVLINK
published: '2024-10-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2kPAn5jdO72CBVl1-NujeYHQXNJnNTgH5tZ_QdJWYdk8Sd3jVyJSbnCmx0bVEKQa_Ie4VwkfZ7lOflsRtZCUBP8
references: []
---

# WAVLINK多款产品 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2kPAn5jdO72CBVl1-NujeYHQXNJnNTgH5tZ_QdJWYdk8Sd3jVyJSbnCmx0bVEKQa_Ie4VwkfZ7lOflsRtZCUBP8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：WAVLINK
- **收录日期**：2024-10-29
- **PoC 状态**：Not yet public

## 描述

WAVLINK WN530HG4等都是中国睿因（WAVLINK）公司的产品。WAVLINK WN530HG4是一个无线路由器。WAVLINK WN530H4是一款路由器。WAVLINK WN572HG3是一个无线路由器。 WAVLINK多款产品存在命令注入漏洞，该漏洞源于文件firewall.cgi的功能set_ipv6的参数dhcpGateway会导致命令注入。以下产品及版本受到影响：WAVLINK WN530H4 20220721版本、WN530HG4 20220809版本和WN572HG3 WO 20221028版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
