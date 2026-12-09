---
title: VMware Aria Operations for Networks exportPDF 代码注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: vmware
product: VMware Aria Operations for Networks
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8Pvou34iCeedN5hRUBgDEMXVJ9WQDvR6xJ52qPF2ZZtLLaEOndryxlY11TWiG7Q41uNsaYM9l5HASRG06aCqeUeYjZKqyDREznupHHfRNVP3-MlnpDZj5CDYSg
references:
- https://www.zerodayinitiative.com/advisories/ZDI-23-842/
- https://nvd.nist.gov/vuln/detail/cve-2023-20889
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/23674
- https://www.hkcert.org/tc/security-bulletin/vmware-aria-operations-for-networks-multiple-vulnerabilities_20230609
- https://www.fortiguard.fortinet.com/tw/outbreak-alert/vmware-aria-command-injection
- https://www.govcert.gov.hk/tc/alerts_detail.php?id=1038
- https://www.cloudsek.com/blog/cve-2023-20887-leads-to-rce-in-vmware-aria-operations-for-networks
- https://www.h3c.com/cn/d_202309/1930999_30003_0.htm
- https://threatprotect.qualys.com/2023/06/15/vmware-patched-multiple-critical-vulnerabilities-in-aria-operations-for-networks-cve-2023-20887-cve-2023-20888-and-cve-2023-20889/
- https://www.tenable.com/plugins/nessus/177347
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:CTS:VMWARE-ARIA-PDF-RCE.html
- https://vulners.com/search?query=reporter%3A%22Sina%20Kheirkhah%20%28%40SinSinology%29%20of%20Summoning%20Team%20%28%40SummoningTeam%29%22&skip=80
---

# VMware Aria Operations for Networks exportPDF 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8Pvou34iCeedN5hRUBgDEMXVJ9WQDvR6xJ52qPF2ZZtLLaEOndryxlY11TWiG7Q41uNsaYM9l5HASRG06aCqeUeYjZKqyDREznupHHfRNVP3-MlnpDZj5CDYSg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：VMware Aria Operations for Networks
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

VMware存在代码注入漏洞。此漏洞是由于pdfexport对于onwebkitanimationstart参数缺乏验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-23-842/
- https://nvd.nist.gov/vuln/detail/cve-2023-20889
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/23674
- https://www.hkcert.org/tc/security-bulletin/vmware-aria-operations-for-networks-multiple-vulnerabilities_20230609
- https://www.fortiguard.fortinet.com/tw/outbreak-alert/vmware-aria-command-injection
- https://www.govcert.gov.hk/tc/alerts_detail.php?id=1038
- https://www.cloudsek.com/blog/cve-2023-20887-leads-to-rce-in-vmware-aria-operations-for-networks
- https://www.h3c.com/cn/d_202309/1930999_30003_0.htm
- https://threatprotect.qualys.com/2023/06/15/vmware-patched-multiple-critical-vulnerabilities-in-aria-operations-for-networks-cve-2023-20887-cve-2023-20888-and-cve-2023-20889/
- https://www.tenable.com/plugins/nessus/177347
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:CTS:VMWARE-ARIA-PDF-RCE.html
- https://vulners.com/search?query=reporter%3A%22Sina%20Kheirkhah%20%28%40SinSinology%29%20of%20Summoning%20Team%20%28%40SummoningTeam%29%22&skip=80
