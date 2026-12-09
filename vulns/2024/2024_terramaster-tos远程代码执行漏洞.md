---
title: TerraMaster TOS远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: terra-master
product: TerraMaster TOS
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H3mARG_dqF4ShRO6-AHNlycKjkV3-NKnJ60NZXbJZJuxs1pq75WhTHsNz2_v9PelU3FoFXz6Af5XY4LtmOrxF4mn
references:
- https://www.sentinelone.com/vulnerability-database/cve-2020-28188/
- https://nvd.nist.gov/vuln/detail/cve-2022-24990
- https://www.rapid7.com/db/vulnerabilities/terramaster-tos-cve-2020-28188/
- https://www.sonicwall.com/blog/terramaster-remote-command-execution-vulnerability
- https://ssd-disclosure.com/ssd-advisory-terramaster-os-exportuser-php-remote-code-execution/
- https://app.opencve.io/cve/?vendor=terra-master
- https://brandefense.io/security-news/critical-security-vulnerabilities-detected-in-terramaster-tos/
- https://github.com/ZZ-SOCMAP/CVE-2022-24990
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/TerraMaster-TOS-createRaid-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2022-24989.md
- https://zhuanlan.zhihu.com/p/646400737
- https://blog.csdn.net/qq_36334672/article/details/136450448
- https://www.cdcxht.com/4/9516/1518427
- https://avd.aliyun.com/product?prod=terramaster_operating_system&page=1
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-00663
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-34510
- https://www.exploit-db.com/exploits/50635
- https://www.exploit-db.com/exploits/49321
- https://www.saury.net/2514.html
---

# TerraMaster TOS远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H3mARG_dqF4ShRO6-AHNlycKjkV3-NKnJ60NZXbJZJuxs1pq75WhTHsNz2_v9PelU3FoFXz6Af5XY4LtmOrxF4mn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：TerraMaster TOS
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

TerraMaster TOS存在远程代码执行漏洞。此漏洞是由于验证不正确导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2020-28188/
- https://nvd.nist.gov/vuln/detail/cve-2022-24990
- https://www.rapid7.com/db/vulnerabilities/terramaster-tos-cve-2020-28188/
- https://www.sonicwall.com/blog/terramaster-remote-command-execution-vulnerability
- https://ssd-disclosure.com/ssd-advisory-terramaster-os-exportuser-php-remote-code-execution/
- https://app.opencve.io/cve/?vendor=terra-master
- https://brandefense.io/security-news/critical-security-vulnerabilities-detected-in-terramaster-tos/
- https://github.com/ZZ-SOCMAP/CVE-2022-24990
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/TerraMaster-TOS-createRaid-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2022-24989.md
- https://zhuanlan.zhihu.com/p/646400737
- https://blog.csdn.net/qq_36334672/article/details/136450448
- https://www.cdcxht.com/4/9516/1518427
- https://avd.aliyun.com/product?prod=terramaster_operating_system&page=1
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-00663
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-34510
- https://www.exploit-db.com/exploits/50635
- https://www.exploit-db.com/exploits/49321
- https://www.saury.net/2514.html
