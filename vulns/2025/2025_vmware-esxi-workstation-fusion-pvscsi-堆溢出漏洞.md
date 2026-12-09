---
title: VMware ESXi、Workstation、Fusion PVSCSI 堆溢出漏洞
cve: ''
severity: 严重
type: 堆溢出
vendor: vmware
product: VMware ESXi Workstation Fusion
published: '2025-07-17 11:38:15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W-bOXNn5VOwcFNGaqnZ2P3S90chpZqohByFwlrRX9TEmSV5sS5FsPgahiCdrlQYv_DXJuMkoP933XIKUnrM45xOwW4EOMoBoksBqKd6V4C0
references:
- https://stack.chaitin.com/vuldb/detail/24e0a7d6-acae-4f8c-a101-506640165294
- https://avd.aliyun.com/detail?id=AVD-2025-41238
- https://cve.imfht.com/detail/CVE-2025-41238
- https://starmap.dbappsecurity.com.cn/info/11477
- https://www.dinghui.org/vmsa-2025-0013.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-41238
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://github.com/advisories/GHSA-x6g2-w5w8-r8xx
- https://www.tenable.com/cve/CVE-2025-41238
- https://www.sentinelone.com/vulnerability-database/cve-2025-41238/
---

# VMware ESXi、Workstation、Fusion PVSCSI 堆溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W-bOXNn5VOwcFNGaqnZ2P3S90chpZqohByFwlrRX9TEmSV5sS5FsPgahiCdrlQYv_DXJuMkoP933XIKUnrM45xOwW4EOMoBoksBqKd6V4C0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：堆溢出
- **影响产品**：VMware ESXi Workstation Fusion
- **收录日期**：2025-07-17 11:38:15
- **PoC 状态**：Not yet public

## 描述

PVSCSI（半虚拟化 SCSI）控制器中的堆溢出漏洞可能导致越界写入。攻击者必须拥有虚拟机的本地管理员权限才能利用此漏洞。攻击者可以利用此漏洞在虚拟机的 VMX 进程在主机上运行的同时执行代码。在 ESXi 上，漏洞利用过程包含在 VMX 沙箱中，并且仅在不受支持的配置下才可利用。在 Workstation 和 Fusion 上，利用此漏洞可能导致在安装了 Workstation 或 Fusion 的宿主机上执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/24e0a7d6-acae-4f8c-a101-506640165294
- https://avd.aliyun.com/detail?id=AVD-2025-41238
- https://cve.imfht.com/detail/CVE-2025-41238
- https://starmap.dbappsecurity.com.cn/info/11477
- https://www.dinghui.org/vmsa-2025-0013.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-41238
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://github.com/advisories/GHSA-x6g2-w5w8-r8xx
- https://www.tenable.com/cve/CVE-2025-41238
- https://www.sentinelone.com/vulnerability-database/cve-2025-41238/
