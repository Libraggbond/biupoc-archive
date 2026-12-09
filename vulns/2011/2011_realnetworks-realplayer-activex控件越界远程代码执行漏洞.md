---
title: RealNetworks RealPlayer ActiveX控件越界远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: RealNetworks RealPlayer
published: '2011-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nNsDj-0hWjUPyS5kICnSa9YASnt2XA3xmmx6WA1fjbv8dkg3X1fH_M8cwx2GJJuIiiSzKQ1ZiFf3Jc12neNiwL-Wf-_LEzqx5wAoREJK7rO0gSQYbSog1prGsetsHw
references:
- https://qkl.seebug.org/vuldb/ssvid-20890
- https://nvd.nist.gov/vuln/detail/CVE-2011-2953
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2011/msvr11-003
- http://service.real.com/realplayer/security/08162011_player/en/
- https://vulners.com/search/tags/%E8%B6%8A%E7%95%8C%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E
---

# RealNetworks RealPlayer ActiveX控件越界远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nNsDj-0hWjUPyS5kICnSa9YASnt2XA3xmmx6WA1fjbv8dkg3X1fH_M8cwx2GJJuIiiSzKQ1ZiFf3Jc12neNiwL-Wf-_LEzqx5wAoREJK7rO0gSQYbSog1prGsetsHw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：RealNetworks RealPlayer
- **收录日期**：2011-08-19
- **PoC 状态**：Not yet public

## 描述

RealNetworks RealPlayer ActiveX控件存在一个越界安全漏洞，攻击者构建恶意WEB页，诱使用户解析，可以应用程序上下文执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-20890
- https://nvd.nist.gov/vuln/detail/CVE-2011-2953
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2011/msvr11-003
- http://service.real.com/realplayer/security/08162011_player/en/
- https://vulners.com/search/tags/%E8%B6%8A%E7%95%8C%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E
