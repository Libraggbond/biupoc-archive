---
title: VMware ESXi、Workstation、Fusion vSockets 信息泄露漏洞
cve: ''
severity: 高危
type: 内存安全
vendor: vmware
product: VMware ESXi Workstation Fusion
published: '2025-07-17 11:37:54'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7Tb7TNXWs2a6eAsK_dMVbb-Z1f4l98KgFq-YoThfzZzju6DKxk7Z6jKS1XArm5289T733jUxtwwjYS1CoH_9Ree_Bq775cil55V1SFOOoLSAlXaIrA
references:
- https://avd.aliyun.com/detail?id=AVD-2025-41239
- https://stack.chaitin.com/vuldb/detail/b9755b85-ffe8-4458-8686-b59cc9321b38
- https://www.sentinelone.com/vulnerability-database/cve-2025-41239/
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://nvd.nist.gov/vuln/detail/CVE-2025-41239
- https://github.com/advisories/GHSA-8p72-rxh7-qv97
- https://www.tenable.com/plugins/nessus/247827
- https://threatprotect.qualys.com/2025/07/16/vmware-esxi-workstation-fusion-and-tools-multiple-vulnerabilities-cve-2025-41236-cve-2025-41237-cve-2025-41238-cve-2025-41239/
---

# VMware ESXi、Workstation、Fusion vSockets 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7Tb7TNXWs2a6eAsK_dMVbb-Z1f4l98KgFq-YoThfzZzju6DKxk7Z6jKS1XArm5289T733jUxtwwjYS1CoH_9Ree_Bq775cil55V1SFOOoLSAlXaIrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：内存安全
- **影响产品**：VMware ESXi Workstation Fusion
- **收录日期**：2025-07-17 11:37:54
- **PoC 状态**：Not yet public

## 描述

此信息泄露漏洞源于在 vSockets 中使用未初始化的内存。攻击者必须拥有虚拟机的本地管理权限才能利用此漏洞。成功利用此漏洞可能导致与 vSockets 通信的进程发生内存泄漏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-41239
- https://stack.chaitin.com/vuldb/detail/b9755b85-ffe8-4458-8686-b59cc9321b38
- https://www.sentinelone.com/vulnerability-database/cve-2025-41239/
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://nvd.nist.gov/vuln/detail/CVE-2025-41239
- https://github.com/advisories/GHSA-8p72-rxh7-qv97
- https://www.tenable.com/plugins/nessus/247827
- https://threatprotect.qualys.com/2025/07/16/vmware-esxi-workstation-fusion-and-tools-multiple-vulnerabilities-cve-2025-41236-cve-2025-41237-cve-2025-41238-cve-2025-41239/
