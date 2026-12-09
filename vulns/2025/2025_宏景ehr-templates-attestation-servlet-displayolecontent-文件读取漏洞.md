---
title: 宏景eHR /templates/attestation/../../servlet/DisplayOleContent 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: 宏景
product: 宏景eHR
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Krbg2YKFIIzXSPkykTZRoMUxDGwOrPMdAF91wRGMGi50zhtHVM4oV8PKgd3CS59Hcx-0Uj3Y62lU10-2pNrRhtjlCk-Adyc4dE_Ygrqi7UWZhn17m5pNe3WRUEiTlHjwp4w3hJos28c
references:
- https://www.ddpoc.com/DVB-2024-7334.html
- https://nosec.org/m/share/5891.html
- https://cn-sec.com/archives/4235766.html
- https://www.gm7.org/archives/32778
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 宏景eHR /templates/attestation/../../servlet/DisplayOleContent 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Krbg2YKFIIzXSPkykTZRoMUxDGwOrPMdAF91wRGMGi50zhtHVM4oV8PKgd3CS59Hcx-0Uj3Y62lU10-2pNrRhtjlCk-Adyc4dE_Ygrqi7UWZhn17m5pNe3WRUEiTlHjwp4w3hJos28c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：宏景eHR
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

宏景eHR是一款人力资源管理系统。该漏洞存在于/templates/attestation/../../servlet/DisplayOleContent接口，攻击者可以通过构造恶意请求读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7334.html
- https://nosec.org/m/share/5891.html
- https://cn-sec.com/archives/4235766.html
- https://www.gm7.org/archives/32778
- https://zhuanlan.zhihu.com/p/1932214870562047555
