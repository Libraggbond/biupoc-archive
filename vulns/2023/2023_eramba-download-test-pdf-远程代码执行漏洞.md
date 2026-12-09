---
title: Eramba download-test-pdf 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Eramba
published: '2023-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JEjDNYovqtrsotux5crizpOD4TAQ_19Z65KfVXeJJ_ZbYe2HApdWVpAF5_0tw2msNlcnYELtatb7sK9cEI4KudLiYFykogc97L4M3g
references:
- https://cn-sec.com/archives/1961543.html
- https://www.rapid7.com/db/modules/exploit/linux/http/eramba_rce/
- https://vulners.com/packetstorm/PACKETSTORM:173888
- https://www.fortiguard.com/encyclopedia/ips/57603
- https://nvd.nist.gov/vuln/detail/CVE-2023-36255
- https://trovent.io/security-advisory-2303-01/
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/linux/http/eramba_rce.rb
- https://sploitus.com/exploit?id=PACKETSTORM:190048
- https://www.redteam.wang/static/downloads/2023hvvday%20POC%E9%9B%86%E5%90%88.pdf
- https://attackerkb.com/contributors/msutovsky-r7
---

# Eramba download-test-pdf 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JEjDNYovqtrsotux5crizpOD4TAQ_19Z65KfVXeJJ_ZbYe2HApdWVpAF5_0tw2msNlcnYELtatb7sK9cEI4KudLiYFykogc97L4M3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Eramba
- **收录日期**：2023-08-03
- **PoC 状态**：Not yet public

## 描述

Eramba是英国Eramba公司的一款开源的企业级IT治理应用程序。该程序具有IT安全、合规性审计分析等功能。 Eramba 3.19.1版本存在代码注入漏洞，该漏洞源于Eramba Web 应用程序允许经过身份验证的用户的代码执行，攻击者利用该漏洞可以修改 URL 中的参数path，在应用程序运行的用户帐户上下文中执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/1961543.html
- https://www.rapid7.com/db/modules/exploit/linux/http/eramba_rce/
- https://vulners.com/packetstorm/PACKETSTORM:173888
- https://www.fortiguard.com/encyclopedia/ips/57603
- https://nvd.nist.gov/vuln/detail/CVE-2023-36255
- https://trovent.io/security-advisory-2303-01/
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/linux/http/eramba_rce.rb
- https://sploitus.com/exploit?id=PACKETSTORM:190048
- https://www.redteam.wang/static/downloads/2023hvvday%20POC%E9%9B%86%E5%90%88.pdf
- https://attackerkb.com/contributors/msutovsky-r7
