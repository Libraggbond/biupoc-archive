---
title: Polycom视频会议系统权限绕过致远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: OM视频会议系统
published: '2024-12-09 17:57:01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Bumc5Vh1fNp297PL4wHgF3xQoFQiSAaki5_RCNXxTRIOkYs23-wABdkvUZ1_eQcN1UNuVtNT29wOUfeMhbtUQKwiNGCgV59ew3UZxSUZvtAYFJGMW7BI2hEzmw
references:
- https://www.secevery.com/toBugInfo?id=1866066480909303810
- https://www.anquanke.com/post/id/87241
- https://cloud.tencent.com/developer/article/1153921
- https://www.4hou.com/posts/GvXK
- https://staaldraad.github.io/2017/11/12/polycom-hdx-rce/
- https://vulncheck.com/advisories/polycom-hdx-series-telnet-rce
- https://www.zhihu.com/column/p/31211813
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/unix/misc/polycom_hdx_traceroute_exec.rb
---

# Polycom视频会议系统权限绕过致远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bumc5Vh1fNp297PL4wHgF3xQoFQiSAaki5_RCNXxTRIOkYs23-wABdkvUZ1_eQcN1UNuVtNT29wOUfeMhbtUQKwiNGCgV59ew3UZxSUZvtAYFJGMW7BI2hEzmw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：OM视频会议系统
- **收录日期**：2024-12-09 17:57:01
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1866066480909303810
- https://www.anquanke.com/post/id/87241
- https://cloud.tencent.com/developer/article/1153921
- https://www.4hou.com/posts/GvXK
- https://staaldraad.github.io/2017/11/12/polycom-hdx-rce/
- https://vulncheck.com/advisories/polycom-hdx-series-telnet-rce
- https://www.zhihu.com/column/p/31211813
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/unix/misc/polycom_hdx_traceroute_exec.rb
