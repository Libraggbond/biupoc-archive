---
title: HP PCM/PCM+/IDM Agent 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: HP PCM PCM+ IDM Agent
published: '2013-09-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PPEtKXtRCorhbPzA7x79p8G0HP_1yxbVwFOjMJX-5fWcySSCr89Z_qEm88dMdUjnIzqbrc1a11KH0Nlh6i2O0fNwHyzhrP4
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-4810
- https://avd.aliyun.com/detail?id=AVD-2013-4812
- https://cve.imfht.com/detail/CVE-2013-4813?lang=en
- https://github.com/advisories/GHSA-mm58-72w4-25hp
- https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2013-4810
- https://www.exploit-db.com/exploits/28713/
- https://adderwell.com/html/wlrqffzx/25617.html
- https://cyberflow.beyazhacker.com/cve/cve-2013-4810-hp-multiple-products-remote-code-execution-vulnerability
---

# HP PCM/PCM+/IDM Agent 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PPEtKXtRCorhbPzA7x79p8G0HP_1yxbVwFOjMJX-5fWcySSCr89Z_qEm88dMdUjnIzqbrc1a11KH0Nlh6i2O0fNwHyzhrP4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：HP PCM PCM+ IDM Agent
- **收录日期**：2013-09-16
- **PoC 状态**：Not yet public

## 描述

HP ProCurve Manager Plus（又名PCM+）是美国惠普（HP）公司的一套基于Windows的网络管理平台。HP Identity Driven Manager（IDM）是其中的一个可对网络安全和性能进行配置的插件。 HP PCM、PCM+和IDM中的Agent(又名AgentController)的servlet应用程序中存在命令注入漏洞。远程攻击者可借助HEAD请求利用该漏洞执行任意命令。以下版本受到影响：HP PCM 3.20和4.0版本，PCM+ 3.20和4.0版本，IDM 4.0版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-4810
- https://avd.aliyun.com/detail?id=AVD-2013-4812
- https://cve.imfht.com/detail/CVE-2013-4813?lang=en
- https://github.com/advisories/GHSA-mm58-72w4-25hp
- https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2013-4810
- https://www.exploit-db.com/exploits/28713/
- https://adderwell.com/html/wlrqffzx/25617.html
- https://cyberflow.beyazhacker.com/cve/cve-2013-4810-hp-multiple-products-remote-code-execution-vulnerability
