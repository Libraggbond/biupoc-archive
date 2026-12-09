---
title: Netty 资源管理错误漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Netty
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0Lgyb1XlbpSZ0ioZ3u_ExcjrzC5eSaNnOi4I1y4VkXwSCFzcaaQYf3rVnjYfUWiLoOQSxojQdv50
references:
- https://avd.aliyun.com/detail?id=AVD-2021-37137
- https://cve.imfht.com/detail/CVE-2024-47535
- https://www.knowsafe.com/ti/info/0/993290
- https://cve.imfht.com/detail/CVE-2025-25193
- https://avd.aliyun.com/product?prod=netty
- https://www.oscs1024.com/hd/MPS-4bv1-8ho6
- https://avd.aliyun.com/detail?id=AVD-2025-58056
- https://github.com/netty/netty/security/advisories
- https://app.opencve.io/cve/?vendor=netty
---

# Netty 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0Lgyb1XlbpSZ0ioZ3u_ExcjrzC5eSaNnOi4I1y4VkXwSCFzcaaQYf3rVnjYfUWiLoOQSxojQdv50) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Netty
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

Netty是Netty社区的一款非阻塞I/O客户端-服务器框架，它主要用于开发Java网络应用程序，如协议服务器和客户端等。 Netty 4.1.118.Final及之前版本存在资源管理错误漏洞，该漏洞源于Windows环境下对不存在的大文件读取未正确处理，可能引发拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2021-37137
- https://cve.imfht.com/detail/CVE-2024-47535
- https://www.knowsafe.com/ti/info/0/993290
- https://cve.imfht.com/detail/CVE-2025-25193
- https://avd.aliyun.com/product?prod=netty
- https://www.oscs1024.com/hd/MPS-4bv1-8ho6
- https://avd.aliyun.com/detail?id=AVD-2025-58056
- https://github.com/netty/netty/security/advisories
- https://app.opencve.io/cve/?vendor=netty
