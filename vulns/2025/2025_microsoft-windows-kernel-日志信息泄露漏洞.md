---
title: Microsoft Windows Kernel 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: microsoft
product: Windows
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C8rutas_dXabqh-kusIMx_M6ZVvQ6Lyaew2p42HDWxWUcbVIDa6jYFPGSCuZNa2Fekd8-rdvnjpqPrR_S-50BmEmGPPilEHS5cUPjQ
references:
- https://avd.aliyun.com/detail?id=AVD-2026-32215
- https://cve.imfht.com/detail/CVE-2025-48808
- https://avd.aliyun.com/detail?id=AVD-2026-32218
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-20172
- https://www.sxxdckj.com/cms/a/Microsoft-Windows-Kernel-ri-zhi-xin-xi-xie-lou-lou-dong.html
- https://avd.aliyun.com/detail?id=AVD-2026-32217
- https://www.sentinelone.com/vulnerability-database/cve-2026-20818/
- https://windowsforum.com/threads/cve-2026-32217-windows-kernel-info-leak-local-log-data-exposure-guide.412864/
- https://datacomm.com/feed-post/cve-2026-32217-windows-kernel-information-disclosure-vulnerability/
- https://support.microsoft.com/zh-cn/topic/windows-%E5%86%85%E6%A0%B8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E-2017-%E5%B9%B4-6-%E6%9C%88-13-%E6%97%A5-a1a4bd93-3ffe-c373-7cd2-1eeff9dd1db9
---

# Microsoft Windows Kernel 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C8rutas_dXabqh-kusIMx_M6ZVvQ6Lyaew2p42HDWxWUcbVIDa6jYFPGSCuZNa2Fekd8-rdvnjpqPrR_S-50BmEmGPPilEHS5cUPjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Windows
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows Kernel是美国微软（Microsoft）公司的Windows操作系统的内核。 Microsoft Windows Kernel Memory存在日志信息泄露漏洞。攻击者利用该漏洞可以获取敏感信息。以下产品和版本受到影响：Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for x64-based Systems,Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 23H2 for ARM64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025,Windows 10 Version 1607 for x64-based Systems,Windows 10 Version 1607 for 32-bit Systems,Windows 10 for x64-based Systems,Windows Server 2016,Windows 10 Version 1809 for x64-based Systems,Windows Server 2019,Windows 10 for 32-bit Systems,Windows Server 2016 (Server Core installation),Windows Server 2019 (Server Core installation)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2026-32215
- https://cve.imfht.com/detail/CVE-2025-48808
- https://avd.aliyun.com/detail?id=AVD-2026-32218
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-20172
- https://www.sxxdckj.com/cms/a/Microsoft-Windows-Kernel-ri-zhi-xin-xi-xie-lou-lou-dong.html
- https://avd.aliyun.com/detail?id=AVD-2026-32217
- https://www.sentinelone.com/vulnerability-database/cve-2026-20818/
- https://windowsforum.com/threads/cve-2026-32217-windows-kernel-info-leak-local-log-data-exposure-guide.412864/
- https://datacomm.com/feed-post/cve-2026-32217-windows-kernel-information-disclosure-vulnerability/
- https://support.microsoft.com/zh-cn/topic/windows-%E5%86%85%E6%A0%B8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E-2017-%E5%B9%B4-6-%E6%9C%88-13-%E6%97%A5-a1a4bd93-3ffe-c373-7cd2-1eeff9dd1db9
