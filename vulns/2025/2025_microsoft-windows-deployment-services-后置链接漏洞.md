---
title: Microsoft Windows Deployment Services 后置链接漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: microsoft
product: Windows
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2sgh-yvrHvkh4VasiMKe4vRY5XK6u6k6pLdy41VdF7SKD3nrDRV0uYsV-TcM9zU-7Vx273UUsmjL5mRFSN-AhtRQELlvOVlGoO3uwB377cMVHTk
references:
- https://www.secrss.com/articles/75547
- https://cve.imfht.com/detail/CVE-2025-21347
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-21347
- https://support.microsoft.com/zh-tw/topic/windows-%E9%83%A8%E7%BD%B2%E6%9C%8D%E5%8B%99-wds-hands-free-%E8%88%87-cve-2026-0386-%E7%9B%B8%E9%97%9C%E7%9A%84%E9%83%A8%E7%BD%B2%E5%BC%B7%E5%8C%96%E6%8C%87%E5%BC%95-0daa3a3c-f3cd-4291-9147-a459c290c462
- https://support.microsoft.com/en-us/topic/windows-deployment-services-wds-hands-free-deployment-hardening-guidance-related-to-cve-2026-0386-0daa3a3c-f3cd-4291-9147-a459c290c462
- https://www.sentinelone.com/vulnerability-database/cve-2026-0386/
- https://4sysops.com/archives/microsoft-discontinues-support-for-answer-files-unattendxml-in-windows-deployment-services-wds-reasons-and-alternatives/
- https://www.anquanke.com/post/id/172888
---

# Microsoft Windows Deployment Services 后置链接漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2sgh-yvrHvkh4VasiMKe4vRY5XK6u6k6pLdy41VdF7SKD3nrDRV0uYsV-TcM9zU-7Vx273UUsmjL5mRFSN-AhtRQELlvOVlGoO3uwB377cMVHTk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Windows
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows Deployment Services是美国微软（Microsoft）公司的Windows部署服务（远程安装服务 (RIS) 的更新和重新设计版本）的设置容器，可以使用它通过基于网络的无人值守安装来设置新计算机。 Microsoft Windows Deployment Services存在后置链接漏洞。攻击者利用该漏洞导致系统拒绝服务。以下产品和版本受到影响：Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 1809 for x64-based Systems,Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 11 Version 24H2 for ARM64-based Systems,Windows 10 for 32-bit Systems,Windows 10 for x64-based Systems,Windows 10 Version 1607 for 32-bit Systems,Windows 10 Version 1607 for x64-based Systems,Windows Server 2016,Windows Server 2016 (Server Core installation),Windows Server 2012,Windows Server 2012 (Server Core installation),Windows Server 2012 R2,Windows Server 2012 R2 (Server Core installation),Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/75547
- https://cve.imfht.com/detail/CVE-2025-21347
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-21347
- https://support.microsoft.com/zh-tw/topic/windows-%E9%83%A8%E7%BD%B2%E6%9C%8D%E5%8B%99-wds-hands-free-%E8%88%87-cve-2026-0386-%E7%9B%B8%E9%97%9C%E7%9A%84%E9%83%A8%E7%BD%B2%E5%BC%B7%E5%8C%96%E6%8C%87%E5%BC%95-0daa3a3c-f3cd-4291-9147-a459c290c462
- https://support.microsoft.com/en-us/topic/windows-deployment-services-wds-hands-free-deployment-hardening-guidance-related-to-cve-2026-0386-0daa3a3c-f3cd-4291-9147-a459c290c462
- https://www.sentinelone.com/vulnerability-database/cve-2026-0386/
- https://4sysops.com/archives/microsoft-discontinues-support-for-answer-files-unattendxml-in-windows-deployment-services-wds-reasons-and-alternatives/
- https://www.anquanke.com/post/id/172888
