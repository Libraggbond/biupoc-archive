---
title: Microsoft Windows Common Log File System Driver 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: microsoft
product: Windows
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IeY80xJIp8R75fvkEA5RkJhGFhN7E7d6oXwtud0zhkycU0J1t0hOEzCiXYZEB74MpT5n7XPS047p8WArvbPPlsKjyY1MUAt3gTfRut4sStVcj044w30ztqvaqUvrxoU34FcI
references:
- https://cve.imfht.com/detail/CVE-2025-32701
- https://nvd.nist.gov/vuln/detail/CVE-2025-32701
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-32701
- https://www.huorong.cn/document/tech/leak_report/1956
- https://www.secrss.com/articles/76599
- https://www.venustech.com.cn/new_type/aqtg/20260114/29094.html
- https://it.baiyunu.edu.cn/info/1221/3511.htm
- https://blog.nsfocus.net/5-2/
- https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2025-033/
- https://nvd.nist.gov/vuln/detail/CVE-2025-29824
- https://zeropath.com/blog/windows-clfs-zero-day-cve-2025-32701
- https://medium.com/s2wblog/analysis-of-windows-common-log-file-system-driver-vulnerability-cve-2025-32713-97422b699d54
---

# Microsoft Windows Common Log File System Driver 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IeY80xJIp8R75fvkEA5RkJhGFhN7E7d6oXwtud0zhkycU0J1t0hOEzCiXYZEB74MpT5n7XPS047p8WArvbPPlsKjyY1MUAt3gTfRut4sStVcj044w30ztqvaqUvrxoU34FcI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Windows
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows Common Log File System Driver是美国微软（Microsoft）公司的通用日志文件系统 (CLFS) API 提供了一个高性能、通用的日志文件子系统，专用客户端应用程序可以使用该子系统并且多个客户端可以共享以优化日志访问。 Microsoft Windows Common Log File System Driver存在资源管理错误漏洞。以下产品和版本受到影响：Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 1809 for x64-based Systems,Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025,Windows 10 for 32-bit Systems,Windows 10 for x64-based Systems,Windows 10 Version 1607 for 32-bit Systems,Windows 10 Version 1607 for x64-based Systems,Windows Server 2016,Windows Server 2016 (Server Core installation),Windows Server 2008 for 32-bit Systems Service Pack 2,Windows Server 2008 for 32-bit Systems Service Pack 2 (Server Core installation),Windows Server 2008 for x64-based Systems Service Pack 2,Windows Server 2008 for x64-based Systems Service Pack 2 (Server Core installation),Windows Server 2008 R2 for x64-based Systems Service Pack 1,Windows Server 2008 R2 for x64-based Systems Service Pack 1 (Server Core installation),Windows Server 2012,Windows Server 2012 (Server Core installation),Windows Server 2012 R2,Windows Server 2012 R2 (Server Core installation)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-32701
- https://nvd.nist.gov/vuln/detail/CVE-2025-32701
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-32701
- https://www.huorong.cn/document/tech/leak_report/1956
- https://www.secrss.com/articles/76599
- https://www.venustech.com.cn/new_type/aqtg/20260114/29094.html
- https://it.baiyunu.edu.cn/info/1221/3511.htm
- https://blog.nsfocus.net/5-2/
- https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2025-033/
- https://nvd.nist.gov/vuln/detail/CVE-2025-29824
- https://zeropath.com/blog/windows-clfs-zero-day-cve-2025-32701
- https://medium.com/s2wblog/analysis-of-windows-common-log-file-system-driver-vulnerability-cve-2025-32713-97422b699d54
