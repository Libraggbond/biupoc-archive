---
title: SonicWall SonicOS SSLVPN NACagent 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: sonicwall
product: ssl
published: '2020-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7RFQoc--xexXgt4qaoGDikneDdiXZaoHWwK7f18v_qdweJoX89E0n38-plnboeFLRgxiuvzcRPjeQqfOqU85qwCkQrborYP7KJ2k
references:
- https://stack.chaitin.com/vuldb/detail/0d12c021-14dc-4cfd-86f8-fadb03c4b5f4
---

# SonicWall SonicOS SSLVPN NACagent 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7RFQoc--xexXgt4qaoGDikneDdiXZaoHWwK7f18v_qdweJoX89E0n38-plnboeFLRgxiuvzcRPjeQqfOqU85qwCkQrborYP7KJ2k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：ssl
- **收录日期**：2020-10-12
- **PoC 状态**：Not yet public

## 描述

SonicWall SonicOS SSLVPN NACagent是美国SonicWall公司的一款VPN（虚拟私人网络）客户端应用程序。 SonicOS SSLVPN web interface 存在跨站脚本漏洞，攻击者可利用该漏洞能够在防火墙SSLVPN门户中存储并可能执行任意的JavaScript代码。以下产品及版本受到影响：5.9.1.7版本，5.9.1.13版本，6.5.4.7版本，6.5.1.12版本，6.0.5.3版本，SonicOSv 6.5.4版本，SonicOS 7.0.0.0版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/0d12c021-14dc-4cfd-86f8-fadb03c4b5f4
