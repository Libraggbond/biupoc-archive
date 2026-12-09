---
title: Samba 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Samba
published: '2017-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wezb_kHBZMbvLaYP8xiRpGqBXphWL54grRd_swnaghRfl715RFamNJMYYpxmnqgBafqG-U_uV8Fv
references:
- https://nvd.nist.gov/vuln/detail/CVE-2017-7494
- https://www.samba.org/samba/security/CVE-2017-7494.html
- https://blog.nsfocus.net/samba-remote-code-execution-vulnerability-analysis/
- https://www.anquanke.com/post/id/86165
- https://jfrog.com/blog/cve-2021-44142-critical-samba-vulnerability-allows-remote-code-execution/
- https://nsfocusglobal.com/samba-remote-code-execution-vulnerability-cve-2021-44142/
- https://www.exploit-db.com/exploits/42060
- https://github.com/vulhub/vulhub/blob/master/samba/CVE-2017-7494/README.md
- https://www.rapid7.com/db/vulnerabilities/samba-cve-2017-7494/
- https://kingx.me/samba-rce-cve-2017-7494.html
---

# Samba 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wezb_kHBZMbvLaYP8xiRpGqBXphWL54grRd_swnaghRfl715RFamNJMYYpxmnqgBafqG-U_uV8Fv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Samba
- **收录日期**：2017-05-31
- **PoC 状态**：Not yet public

## 描述

在Samba中发现了远程代码执行缺陷。具有对samba共享的写访问权的恶意经过身份验证的samba客户端可以使用此缺陷以root身份执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2017-7494
- https://www.samba.org/samba/security/CVE-2017-7494.html
- https://blog.nsfocus.net/samba-remote-code-execution-vulnerability-analysis/
- https://www.anquanke.com/post/id/86165
- https://jfrog.com/blog/cve-2021-44142-critical-samba-vulnerability-allows-remote-code-execution/
- https://nsfocusglobal.com/samba-remote-code-execution-vulnerability-cve-2021-44142/
- https://www.exploit-db.com/exploits/42060
- https://github.com/vulhub/vulhub/blob/master/samba/CVE-2017-7494/README.md
- https://www.rapid7.com/db/vulnerabilities/samba-cve-2017-7494/
- https://kingx.me/samba-rce-cve-2017-7494.html
