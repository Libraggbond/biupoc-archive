---
title: Cisco APIC 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: cisco
product: Cisco APIC
published: '2025-03-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/938qqNv1xw5AIYcJk84gRT17X8UKHkt2lu8wHqUZxY96Xz_tNkWoST7Rks18x2NLpnyxgvloq4o
references:
- https://bst.cisco.com/quickview/bug/CSCwk18863
- https://cve.imfht.com/detail/CVE-2025-20116
- https://avd.aliyun.com/detail?id=AVD-2025-20116
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-apic-multi-vulns-9ummtg5
- https://www.tenablecloud.cn/plugins/nessus/134213
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20190501-apic-xss.html
- https://www.synacktiv.com/sites/default/files/2021-11/advisory_APIC_XSS_2021.pdf
- https://cve.imfht.com/product/Cisco%20Application%20Policy%20Infrastructure%20Controller%20(APIC)
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-68730
---

# Cisco APIC 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/938qqNv1xw5AIYcJk84gRT17X8UKHkt2lu8wHqUZxY96Xz_tNkWoST7Rks18x2NLpnyxgvloq4o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Cisco APIC
- **收录日期**：2025-03-01
- **PoC 状态**：Not yet public

## 描述

Cisco APIC是美国思科（Cisco）公司的一款用于 Cisco ACI 交换矩阵自动化和管理的软件。可进行策略实施、健康监控、网络配置等。 Cisco APIC存在跨站脚本漏洞，该漏洞源于Web UI输入验证不当，允许认证用户执行存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bst.cisco.com/quickview/bug/CSCwk18863
- https://cve.imfht.com/detail/CVE-2025-20116
- https://avd.aliyun.com/detail?id=AVD-2025-20116
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-apic-multi-vulns-9ummtg5
- https://www.tenablecloud.cn/plugins/nessus/134213
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20190501-apic-xss.html
- https://www.synacktiv.com/sites/default/files/2021-11/advisory_APIC_XSS_2021.pdf
- https://cve.imfht.com/product/Cisco%20Application%20Policy%20Infrastructure%20Controller%20(APIC)
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-68730
