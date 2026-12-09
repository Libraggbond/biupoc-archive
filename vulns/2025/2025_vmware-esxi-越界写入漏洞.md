---
title: VMware ESXi 越界写入漏洞
cve: ''
severity: 高危
type: 越界访问
vendor: vmware
product: VMware ESXi
published: '2025-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xEzbijzy4S20QIQ7cfJcWvkgOvoS6U5_Yusl0UyAgltxuzjnTYoA7-LH9gbGlq3l2pANlhcocw
references:
- https://stack.chaitin.com/vuldb/detail/7ac7bb4a-58f1-451d-9cae-427e4319348f
- https://starmap.dbappsecurity.com.cn/info/11476
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://nvd.nist.gov/vuln/detail/CVE-2025-22224
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/25390
- https://www.huntress.com/blog/esxi-vm-escape-exploit
- https://www.secrss.com/articles/76327
- https://nic.seu.edu.cn/info/1047/1170.htm
- https://github.com/advisories/GHSA-mw76-72hw-4357
- https://radar.offseq.com/threat/cve-2025-41236-cwe-787-out-of-bounds-write-in-vmwa-ea68248c
---

# VMware ESXi 越界写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xEzbijzy4S20QIQ7cfJcWvkgOvoS6U5_Yusl0UyAgltxuzjnTYoA7-LH9gbGlq3l2pANlhcocw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：越界访问
- **影响产品**：VMware ESXi
- **收录日期**：2025-03-04
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于VMware ESXi产品中的文件系统访问控制机制中。漏洞涉及VMX进程对文件系统的访问控制实现缺陷。当系统处理特定的文件操作请求时，由于权限校验不当，可能导致攻击者绕过现有的安全限制。攻击者需要在VMX进程中具有特定权限才能利用此漏洞。该漏洞的根本原因是文件系统权限检查机制存在设计缺陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/7ac7bb4a-58f1-451d-9cae-427e4319348f
- https://starmap.dbappsecurity.com.cn/info/11476
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://nvd.nist.gov/vuln/detail/CVE-2025-22224
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/25390
- https://www.huntress.com/blog/esxi-vm-escape-exploit
- https://www.secrss.com/articles/76327
- https://nic.seu.edu.cn/info/1047/1170.htm
- https://github.com/advisories/GHSA-mw76-72hw-4357
- https://radar.offseq.com/threat/cve-2025-41236-cwe-787-out-of-bounds-write-in-vmwa-ea68248c
