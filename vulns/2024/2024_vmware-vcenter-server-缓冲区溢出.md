---
title: VMware VCenter Server 缓冲区溢出
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: vmware
product: VMware vCenter Server
published: '2024-06-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Jd5tqcKrY__UuJPXG3wO73-VjfUTHXgclAgS3L9_Z-gd10KkK5DTnJwNVl8eBqoj7Vi1uxBkbfWE_J6ziA
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11519
---

# VMware VCenter Server 缓冲区溢出

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jd5tqcKrY__UuJPXG3wO73-VjfUTHXgclAgS3L9_Z-gd10KkK5DTnJwNVl8eBqoj7Vi1uxBkbfWE_J6ziA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：VMware vCenter Server
- **收录日期**：2024-06-19
- **PoC 状态**：Not yet public

## 描述

VMware vCenter Server DCE/RPC 协议实现中存在堆溢出漏洞，对vCenter Server具有网络访问权限的恶意行为者可能会通过发送特制的网络数据包来触发这些漏洞，成功的利用此漏洞可导致远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11519
