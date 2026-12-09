---
title: libvirt 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: libvirt
published: '2024-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1G4Ee-u4egcCSdAvEj8ZzDTdUCaKFIsXwcBbG78M1pI0oPKbsqVs8_tjKMVU4K_v
references:
- https://stack.chaitin.com/vuldb/detail/25e507f1-e6c4-4214-9706-28e0dadc6b17
---

# libvirt 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1G4Ee-u4egcCSdAvEj8ZzDTdUCaKFIsXwcBbG78M1pI0oPKbsqVs8_tjKMVU4K_v) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：libvirt
- **收录日期**：2024-06-05
- **PoC 状态**：Not yet public

## 描述

libvirt 是一个开源 API、守护进程和管理工具集，主要用于管理虚拟化平台。它提供了一个统一的接口，使得不同的虚拟化技术（如 KVM、Xen、QEMU、VMware、VirtualBox 等）的管理更加简单和一致。弱口令漏洞指的是系统中使用了简单、容易猜测或常见的密码，导致攻击者可以通过猜测或暴力破解的方式轻易获取账户权限，进而访问或控制受影响的系统资源。这种漏洞通常由于缺乏有效的密码策略或用户对安全意识的忽视造成。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/25e507f1-e6c4-4214-9706-28e0dadc6b17
