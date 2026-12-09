---
title: PaloAlto PAN-OS /global-protect/login.esp 存在命令注入漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: PaloAlto PAN-OS
published: '2024-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gw1_1pnU0Cf2xJEtDJKQj48L5fXFt31db_Cy0j2KngtSFVudMjkWDbb9xTh9rinmMEYzY_SCtdKB0GXaLFCqCDQ7yi14RPcYNceCbbWf68khTfmnFWK_DNfGPMJV0w
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=10993
---

# PaloAlto PAN-OS /global-protect/login.esp 存在命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gw1_1pnU0Cf2xJEtDJKQj48L5fXFt31db_Cy0j2KngtSFVudMjkWDbb9xTh9rinmMEYzY_SCtdKB0GXaLFCqCDQ7yi14RPcYNceCbbWf68khTfmnFWK_DNfGPMJV0w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：PaloAlto PAN-OS
- **收录日期**：2024-04-14
- **PoC 状态**：Not yet public

## 描述

Palo Alto Networks PAN-OS是美国Palo Alto Networks公司的一款下一代防火墙软件。Palo Alto Networks PAN-OS 10.2、11.0、11.1存在命令注入漏洞，该漏洞源于GlobalProtect 功能中存在命令注入漏洞，可能使未经身份验证的攻击者在防火墙上以 root权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=10993
