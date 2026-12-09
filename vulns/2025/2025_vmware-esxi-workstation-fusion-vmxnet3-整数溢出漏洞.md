---
title: VMware ESXi、Workstation、Fusion VMXNET3 整数溢出漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: vmware
product: VMware ESXi Workstation Fusion
published: '2025-07-17 11:39:01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g8lgwYzKvIBykIdlA2U3wF5R1iy8bbQKrQ3jHNnE6hYXVLYksOeWSRkAPddly_CLAB3fQghKc3CgBbCdtMDkfxsV6NLzjB-RAoOw0EnzaGxhbRMj
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-41236
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://threatprotect.qualys.com/2025/07/16/vmware-esxi-workstation-fusion-and-tools-multiple-vulnerabilities-cve-2025-41236-cve-2025-41237-cve-2025-41238-cve-2025-41239/
- https://github.com/advisories/GHSA-vvjv-89cj-78fr
- https://www.tenable.com/cve/CVE-2025-41236
- https://avd.aliyun.com/detail?id=AVD-2025-41236
- https://stack.chaitin.com/vuldb/detail/94ae2ad1-d3a7-45ab-ad37-c02b176ada73
- https://www.dinghui.org/vmsa-2025-0013.html
- https://starmap.dbappsecurity.com.cn/info/11475
- https://blog.csdn.net/athink_cn/article/details/149386520
---

# VMware ESXi、Workstation、Fusion VMXNET3 整数溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g8lgwYzKvIBykIdlA2U3wF5R1iy8bbQKrQ3jHNnE6hYXVLYksOeWSRkAPddly_CLAB3fQghKc3CgBbCdtMDkfxsV6NLzjB-RAoOw0EnzaGxhbRMj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：VMware ESXi Workstation Fusion
- **收录日期**：2025-07-17 11:39:01
- **PoC 状态**：Not yet public

## 描述

该整数溢出漏洞存在于 VMXNET3 虚拟网络适配器中。要利用此漏洞，攻击者必须在具有 VMXNET3 虚拟网络适配器的虚拟机上拥有本地管理员权限。成功利用后，攻击者可以在宿主机上实现远程代码执行。注意：非 VMXNET3 虚拟适配器不受此漏洞影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-41236
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://threatprotect.qualys.com/2025/07/16/vmware-esxi-workstation-fusion-and-tools-multiple-vulnerabilities-cve-2025-41236-cve-2025-41237-cve-2025-41238-cve-2025-41239/
- https://github.com/advisories/GHSA-vvjv-89cj-78fr
- https://www.tenable.com/cve/CVE-2025-41236
- https://avd.aliyun.com/detail?id=AVD-2025-41236
- https://stack.chaitin.com/vuldb/detail/94ae2ad1-d3a7-45ab-ad37-c02b176ada73
- https://www.dinghui.org/vmsa-2025-0013.html
- https://starmap.dbappsecurity.com.cn/info/11475
- https://blog.csdn.net/athink_cn/article/details/149386520
