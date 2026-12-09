---
title: Tenda AC9 SetSysTimeCfg 命令注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: Tenda AC9
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jsBhyIR7M9J4HKgyB_8f2OyO4mkhA4yZDq3HDc27X9JpLrVO-YNrCCIQHnHX7L7Nyo5GcTiiZDLGrOZUVS5eaj0NDVlz
references:
- https://nvd.nist.gov/vuln/detail/cve-2022-36273
- https://cvefeed.io/vuln/detail/CVE-2022-36273
- https://www.clouddefense.ai/cve/2022/CVE-2022-36273
- https://cvepremium.circl.lu/vuln/cve-2022-36273
- https://www.fortiguard.com/encyclopedia/ips/52023
- https://github.com/advisories/GHSA-95rc-v396-9w7m
- https://strobes.co/vi/cve/CVE-2022-27022/
- https://vulmon.com/searchpage?q=tenda+ac9+firmware+15.03.2.21+cn
- https://app.opencve.io/cve/?product=ac9&vendor=tenda
- https://blog.talosintelligence.com/vulnerability-spotlight-tenda-ac9-command-nov-2019/
---

# Tenda AC9 SetSysTimeCfg 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jsBhyIR7M9J4HKgyB_8f2OyO4mkhA4yZDq3HDc27X9JpLrVO-YNrCCIQHnHX7L7Nyo5GcTiiZDLGrOZUVS5eaj0NDVlz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：Tenda AC9
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Tenda AC9存在命令注入漏洞。该漏洞是由于应用在处理ntpServer参数时校验不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/cve-2022-36273
- https://cvefeed.io/vuln/detail/CVE-2022-36273
- https://www.clouddefense.ai/cve/2022/CVE-2022-36273
- https://cvepremium.circl.lu/vuln/cve-2022-36273
- https://www.fortiguard.com/encyclopedia/ips/52023
- https://github.com/advisories/GHSA-95rc-v396-9w7m
- https://strobes.co/vi/cve/CVE-2022-27022/
- https://vulmon.com/searchpage?q=tenda+ac9+firmware+15.03.2.21+cn
- https://app.opencve.io/cve/?product=ac9&vendor=tenda
- https://blog.talosintelligence.com/vulnerability-spotlight-tenda-ac9-command-nov-2019/
