---
title: Realtek rtl819x Jungle formIpQoS 栈缓冲区溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: Realtek rtl819x
published: '2024-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ajz4CUIUhFWN1y1fHPR8a0ghjmorTTpoQF3LSnmi1VfBw2S9Be--5-QdSTZMPg2ANewwvsIOVBiu1caBpz0hcz8ch1jUKpWp7u0MeE105FiOUEVW
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-50244
- https://github.com/advisories/GHSA-xvjg-4qjv-mmc7
- https://www.talosintelligence.com/vulnerability_reports/TALOS-2023-1895
- https://cve.imfht.com/detail/CVE-2023-50244
- https://www.cvedetails.com/cve/CVE-2023-50244/
- https://access.redhat.com/security/cve/cve-2023-50244
- https://blog.talosintelligence.com/vulnerability-roundup-july-10-2024/
- https://avd.aliyun.com/detail?id=AVD-2023-50239
---

# Realtek rtl819x Jungle formIpQoS 栈缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ajz4CUIUhFWN1y1fHPR8a0ghjmorTTpoQF3LSnmi1VfBw2S9Be--5-QdSTZMPg2ANewwvsIOVBiu1caBpz0hcz8ch1jUKpWp7u0MeE105FiOUEVW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：Realtek rtl819x
- **收录日期**：2024-08-01
- **PoC 状态**：Not yet public

## 描述

Realtek rtl819x Jungle SDK存在栈缓冲区溢出漏洞。此漏洞是由于formIpQoS接口对于用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-50244
- https://github.com/advisories/GHSA-xvjg-4qjv-mmc7
- https://www.talosintelligence.com/vulnerability_reports/TALOS-2023-1895
- https://cve.imfht.com/detail/CVE-2023-50244
- https://www.cvedetails.com/cve/CVE-2023-50244/
- https://access.redhat.com/security/cve/cve-2023-50244
- https://blog.talosintelligence.com/vulnerability-roundup-july-10-2024/
- https://avd.aliyun.com/detail?id=AVD-2023-50239
