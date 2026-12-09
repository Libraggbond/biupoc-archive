---
title: FortiOS SSL-VPN 缓冲区溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: fortinet
product: FortiOS
published: '2024-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DDBzp4ykRcYE7-CWcYuQytlzvOanHo0E-TcAZ1xkRy6Wi2v6K7uR5Ee5waHgSgc2_Q4QulrE6aNihBPfMNReDQ
references:
- https://www.tenable.com/blog/cve-2023-27997-heap-based-buffer-overflow-in-fortinet-fortios-and-fortiproxy-ssl-vpn-xortigate
- https://zeropath.com/blog/cve-2025-57740-fortinet-ssl-vpn-rdp-bookmark-heap-overflow-summary
- https://kudelskisecurity.com/research/critical-severity-buffer-overflow-0-day-vulnerability-in-fortinet-ssl-vpn-under-active-exploitation
- https://www.tenablecloud.cn/plugins/nessus/177116
- https://www.nics.nat.gov.tw/core_business/information-security_information_sharing/Vulnerability_Alert_Announcements/1243/
- https://www.scribd.com/document/794660133/Fortinet-SSL-VPN%E7%BC%93%E5%86%B2%E5%8C%BA%E6%BA%A2%E5%87%BA%E6%BC%8F%E6%B4%9E-CVE-2022-42475-%E9%A2%84%E8%AD%A6%E9%80%9A%E7%9F%A5
- https://www.sentinelone.com/vulnerability-database/cve-2020-12819/
- https://industrialcyber.co/vulnerabilities/heap-based-buffer-overflow-vulnerability-in-fortinet-fortios-ssl-vpn-appliances-patches-available/
- https://www.reddit.com/r/msp/comments/zkaifb/fortinet_vulnerability_affecting_fortios_sslvpn/
- https://www.fortinet.com/blog/psirt-blogs/analysis-of-fg-ir-22-398-fortios-heap-based-buffer-overflow-in-sslvpnd
- https://www.fortiguard.com/psirt/FG-IR-22-398
- https://www.sentinelone.com/vulnerability-database/cve-2022-42475/
- https://www.gevernova.com/content/dam/cyber_security/global/en_US/pdfs/CVE-2022-42475-Advisory.pdf
- https://nvd.nist.gov/vuln/detail/cve-2022-42475
---

# FortiOS SSL-VPN 缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DDBzp4ykRcYE7-CWcYuQytlzvOanHo0E-TcAZ1xkRy6Wi2v6K7uR5Ee5waHgSgc2_Q4QulrE6aNihBPfMNReDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：FortiOS
- **收录日期**：2024-06-28
- **PoC 状态**：Not yet public

## 描述

FortiOS SSL-VPN中存在一个基于堆栈的缓冲区溢出漏洞。此漏洞是由于对数据缺乏验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/blog/cve-2023-27997-heap-based-buffer-overflow-in-fortinet-fortios-and-fortiproxy-ssl-vpn-xortigate
- https://zeropath.com/blog/cve-2025-57740-fortinet-ssl-vpn-rdp-bookmark-heap-overflow-summary
- https://kudelskisecurity.com/research/critical-severity-buffer-overflow-0-day-vulnerability-in-fortinet-ssl-vpn-under-active-exploitation
- https://www.tenablecloud.cn/plugins/nessus/177116
- https://www.nics.nat.gov.tw/core_business/information-security_information_sharing/Vulnerability_Alert_Announcements/1243/
- https://www.scribd.com/document/794660133/Fortinet-SSL-VPN%E7%BC%93%E5%86%B2%E5%8C%BA%E6%BA%A2%E5%87%BA%E6%BC%8F%E6%B4%9E-CVE-2022-42475-%E9%A2%84%E8%AD%A6%E9%80%9A%E7%9F%A5
- https://www.sentinelone.com/vulnerability-database/cve-2020-12819/
- https://industrialcyber.co/vulnerabilities/heap-based-buffer-overflow-vulnerability-in-fortinet-fortios-ssl-vpn-appliances-patches-available/
- https://www.reddit.com/r/msp/comments/zkaifb/fortinet_vulnerability_affecting_fortios_sslvpn/
- https://www.fortinet.com/blog/psirt-blogs/analysis-of-fg-ir-22-398-fortios-heap-based-buffer-overflow-in-sslvpnd
- https://www.fortiguard.com/psirt/FG-IR-22-398
- https://www.sentinelone.com/vulnerability-database/cve-2022-42475/
- https://www.gevernova.com/content/dam/cyber_security/global/en_US/pdfs/CVE-2022-42475-Advisory.pdf
- https://nvd.nist.gov/vuln/detail/cve-2022-42475
