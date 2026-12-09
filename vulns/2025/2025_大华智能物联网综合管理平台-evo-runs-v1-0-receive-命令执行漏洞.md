---
title: 大华智能物联网综合管理平台 /evo-runs/v1.0/receive 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行,HW-2025
vendor: 大华
product: 大华智能物联网综合管理平台
published: '2025-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qzcSVNbRei-i08AT5xVJDLrZuEjRB4x1K7KjFio7HZkvKOCngKwaEj-pRHRH-ybDFaj-EePZ_WpOk9M0RgV4z4BrnJmGM4fyPtl1_lk9JAR28TbZG8yezR9vhssrCXgduMhasvOhVeQZPE0N
references:
- https://cn-sec.com/archives/4357593.html
- https://cn-sec.com/archives/4692009.html
- https://cn-sec.com/archives/4290680.html
- https://cn-sec.com/archives/4286194.html
- https://cn-sec.com/archives/tag/evo
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00420
- https://laolisafe.com/4782.html
- https://github.com/kk12-30/2025hvv
- http://www.ysfssb.com/index.php/archives/46/
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
---

# 大华智能物联网综合管理平台 /evo-runs/v1.0/receive 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qzcSVNbRei-i08AT5xVJDLrZuEjRB4x1K7KjFio7HZkvKOCngKwaEj-pRHRH-ybDFaj-EePZ_WpOk9M0RgV4z4BrnJmGM4fyPtl1_lk9JAR28TbZG8yezR9vhssrCXgduMhasvOhVeQZPE0N) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行,HW-2025
- **影响产品**：大华智能物联网综合管理平台
- **收录日期**：2025-07-11
- **PoC 状态**：Not yet public

## 描述

大华智能物联网综合管理平台是一款用于智能物联网设备管理的综合平台。该平台的 /evo-runs/v1.0/receive 接口存在命令执行漏洞，攻击者可以通过特定的JSON请求在目标服务器上执行任意命令，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4357593.html
- https://cn-sec.com/archives/4692009.html
- https://cn-sec.com/archives/4290680.html
- https://cn-sec.com/archives/4286194.html
- https://cn-sec.com/archives/tag/evo
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00420
- https://laolisafe.com/4782.html
- https://github.com/kk12-30/2025hvv
- http://www.ysfssb.com/index.php/archives/46/
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
