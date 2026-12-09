---
title: Cisco IOS XE Software 安全漏洞
cve: ''
severity: 高危
type: 其他
vendor: cisco
product: Cisco IOS
published: '2023-10-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rYoi6NfIbHywoYMXcFATZfdWfx8pxYZgByKCU0Smeq4EYH9B5oPJgxrx8gpXi7pSo71MYV_NWoAtNcg
references:
- https://www.cisco.com/c/en/us/support/ios-nx-os-software/ios-xe-17/products-security-advisories-list.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe-webui-privesc-j22SaA4z
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-snmp-x4LPhte
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-wlc-file-uplpd-rHZG9UfC
- https://www.nics.nat.gov.tw/core_business/information_security_information_sharing/Vulnerability_Alert_Announcements/3591cceb-ffa4-4ee1-a0bc-60ef7dad8479/
- https://www.hkcert.org/tc/security-bulletin/cisco-ios-xe-multiple-vulnerabilities_20260326
- https://www.twcert.org.tw/tw/cp-169-10410-5dfbf-1.html
- https://blog.talosintelligence.com/active-exploitation-of-cisco-ios-xe-software/
- https://nvd.nist.gov/vuln/detail/CVE-2023-20198
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe-privesc-su7scvdp
---

# Cisco IOS XE Software 安全漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rYoi6NfIbHywoYMXcFATZfdWfx8pxYZgByKCU0Smeq4EYH9B5oPJgxrx8gpXi7pSo71MYV_NWoAtNcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Cisco IOS
- **收录日期**：2023-10-27
- **PoC 状态**：Not yet public

## 描述

Cisco IOS XE Software是美国思科（Cisco）公司的一个操作系统。用于企业有线和无线访问，汇聚，核心和WAN的单一操作系统，Cisco IOS XE降低了业务和网络的复杂性。 Cisco IOS XE Software存在安全漏洞，该漏洞源于输入验证不足，导致攻击者可以通过web UI功能使用root权限注入命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/ios-nx-os-software/ios-xe-17/products-security-advisories-list.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe-webui-privesc-j22SaA4z
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-snmp-x4LPhte
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-wlc-file-uplpd-rHZG9UfC
- https://www.nics.nat.gov.tw/core_business/information_security_information_sharing/Vulnerability_Alert_Announcements/3591cceb-ffa4-4ee1-a0bc-60ef7dad8479/
- https://www.hkcert.org/tc/security-bulletin/cisco-ios-xe-multiple-vulnerabilities_20260326
- https://www.twcert.org.tw/tw/cp-169-10410-5dfbf-1.html
- https://blog.talosintelligence.com/active-exploitation-of-cisco-ios-xe-software/
- https://nvd.nist.gov/vuln/detail/CVE-2023-20198
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe-privesc-su7scvdp
