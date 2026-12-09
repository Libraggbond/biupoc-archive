---
title: AgentSyste 代理商管理系统 /login.action 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,HW-2025
vendor: ''
product: AgentSyste
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U92ALb4ctl5m-PgPQKQ88gMzzu9duaJP_3e0LEvwxhnTc-vesa7r0voK-TFoU9PSFvTS-pL4QZ7NBnhso2WNp-nN7jrO3Vkwt0-osDjZMhhZ7cZcNp8Z4w
references:
- https://github.com/crushforyou/2025hvv-poc
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5887.html
- https://cn-sec.com/archives/tag/struts2/page/2
- https://cn-sec.com/archives/3957584.html
---

# AgentSyste 代理商管理系统 /login.action 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U92ALb4ctl5m-PgPQKQ88gMzzu9duaJP_3e0LEvwxhnTc-vesa7r0voK-TFoU9PSFvTS-pL4QZ7NBnhso2WNp-nN7jrO3Vkwt0-osDjZMhhZ7cZcNp8Z4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,HW-2025
- **影响产品**：AgentSyste
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

AgentSyste代理商管理系统是一款用于管理代理商的系统。该系统的 login.action 接口存在 Struts2 远程代码执行漏洞，攻击者可以通过构造恶意请求在目标服务器上执行任意代码，导致服务器被完全控制，严重威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/crushforyou/2025hvv-poc
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5887.html
- https://cn-sec.com/archives/tag/struts2/page/2
- https://cn-sec.com/archives/3957584.html
