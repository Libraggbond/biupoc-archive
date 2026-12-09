---
title: Microsoft Windows图形组件远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2016-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wu-VlKcPcnJ8Rn2cerjWXYbIlASHmsQ16kxwg-sYGy15EbZzrvXra-Rb4ZDK4x9om4d2LrQa4oKQpksUt64Rq85UN3gVYEEDvtgB7xwNdwA
references:
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://cloud.tencent.com/developer/article/2592966
- https://www.anquanke.com/post/id/236190
- https://zhuanlan.zhihu.com/p/2037910953812046662
- https://www.tenablecloud.cn/plugins/nessus/82772
- https://support.microsoft.com/zh-cn/topic/ms15-035-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://www.zscaler.com/blogs/security-research/cve-2025-50165-critical-flaw-windows-graphics-component
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-50165
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2025-30388
---

# Microsoft Windows图形组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wu-VlKcPcnJ8Rn2cerjWXYbIlASHmsQ16kxwg-sYGy15EbZzrvXra-Rb4ZDK4x9om4d2LrQa4oKQpksUt64Rq85UN3gVYEEDvtgB7xwNdwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2016-05-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。Graphics是其中的一个图形组件。 Microsoft Windows GDI组件中存在远程执行代码漏洞，该漏洞源于程序无法正确处理内存中的对象。远程攻击者可利用该漏洞控制受影响系统。以下版本受到影响：Microsoft Windows Vista SP2，Windows Server 2008 SP2和R2 SP1，Windows 7 SP1，Windows 8.1，Windows Server 2012 Gold和R2，Windows RT 8.1，Windows 10 Gold和1511。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://cloud.tencent.com/developer/article/2592966
- https://www.anquanke.com/post/id/236190
- https://zhuanlan.zhihu.com/p/2037910953812046662
- https://www.tenablecloud.cn/plugins/nessus/82772
- https://support.microsoft.com/zh-cn/topic/ms15-035-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://www.zscaler.com/blogs/security-research/cve-2025-50165-critical-flaw-windows-graphics-component
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-50165
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2025-30388
