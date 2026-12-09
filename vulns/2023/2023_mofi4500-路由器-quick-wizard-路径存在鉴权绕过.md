---
title: MoFi4500 路由器 /quick/wizard/ 路径存在鉴权绕过
cve: ''
severity: 高危
type: 其他
vendor: ''
product: MoFi4500
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WZ7CbBN_jc3u_NiyLiHV3I5KB2t5wbO2PwN_pU8PnWhe3hgsjAoZL8pnvCDJU-gjc-mvey1Ek5PFqHgOM0gNrZ5Kr5Mlr3CsfKnWNqdhCc9yr6I
references:
- https://cyberonesecurity.com/offensive-security/critical-vulnerabilities-discovered-in-mofi-routers/
- https://nvd.nist.gov/vuln/detail/CVE-2020-13859
- https://qkl.seebug.org/vuldb/ssvid-98372
- https://blog.mirch.io/cve/
- https://nvd.nist.gov/vuln/detail/CVE-2021-13859
- https://osv.dev/vulnerability/CVE-2020-13859
---

# MoFi4500 路由器 /quick/wizard/ 路径存在鉴权绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WZ7CbBN_jc3u_NiyLiHV3I5KB2t5wbO2PwN_pU8PnWhe3hgsjAoZL8pnvCDJU-gjc-mvey1Ek5PFqHgOM0gNrZ5Kr5Mlr3CsfKnWNqdhCc9yr6I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：MoFi4500
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

MoFi4500路由器是一种基于OpenWRT的无线路由器。 MoFi4500路由器的/etc/shadow中存在格式错误和LuCI – OpenWrt配置接口框架中存在逻辑错误，导致用户可以使用未记录的系统帐户无需密码即可登录管理界面。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cyberonesecurity.com/offensive-security/critical-vulnerabilities-discovered-in-mofi-routers/
- https://nvd.nist.gov/vuln/detail/CVE-2020-13859
- https://qkl.seebug.org/vuldb/ssvid-98372
- https://blog.mirch.io/cve/
- https://nvd.nist.gov/vuln/detail/CVE-2021-13859
- https://osv.dev/vulnerability/CVE-2020-13859
