---
title: VMware ESXi、Workstation、Fusion VMCI 整数下溢漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: vmware
product: VMware ESXi、Workstation、Fusion
published: '2025-07-17 11:38:54'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NXQhpZpIMC-xZLKobOb_3snoEN6wc3l-mw_CBSFOwslH3V7InQlk7KO8vbZ1jM5BtxnYIeNINjCFbPExZwLGNoBvPOyp3thyVgZV2nWsU6_X
references:
- https://stack.chaitin.com/vuldb/detail/e9617c6f-82a0-48f4-81d4-b4a649f8b230
- https://www.twcert.org.tw/tw/cp-169-10250-08712-1.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-41237
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://rivers.chaitin.cn/vuldb/e9617c6f-82a0-48f4-81d4-b4a649f8b230
- https://starmap.dbappsecurity.com.cn/info/11476
- https://avd.aliyun.com/detail?id=AVD-2025-41237
- https://www.dinghui.org/vmsa-2025-0013.html
- https://cn-sec.com/archives/4265924.html
- https://www.ithome.com.tw/news/170081
---

# VMware ESXi、Workstation、Fusion VMCI 整数下溢漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NXQhpZpIMC-xZLKobOb_3snoEN6wc3l-mw_CBSFOwslH3V7InQlk7KO8vbZ1jM5BtxnYIeNINjCFbPExZwLGNoBvPOyp3thyVgZV2nWsU6_X) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：VMware ESXi、Workstation、Fusion
- **收录日期**：2025-07-17 11:38:54
- **PoC 状态**：Not yet public

## 描述

该整数下溢漏洞存在于 VMCI（虚拟机通信接口）中，可能导致越界写入。攻击者必须拥有虚拟机的本地管理员权限才能利用该漏洞。攻击者可以利用该漏洞以虚拟机在主机上运行的 VMX 进程的身份执行代码。在 ESXi 上，漏洞利用过程包含在 VMX 沙箱中；而在 Workstation 和 Fusion 上，漏洞利用可能导致在安装 Workstation 或 Fusion 的宿主机上执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e9617c6f-82a0-48f4-81d4-b4a649f8b230
- https://www.twcert.org.tw/tw/cp-169-10250-08712-1.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-41237
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/35877
- https://rivers.chaitin.cn/vuldb/e9617c6f-82a0-48f4-81d4-b4a649f8b230
- https://starmap.dbappsecurity.com.cn/info/11476
- https://avd.aliyun.com/detail?id=AVD-2025-41237
- https://www.dinghui.org/vmsa-2025-0013.html
- https://cn-sec.com/archives/4265924.html
- https://www.ithome.com.tw/news/170081
