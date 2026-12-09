---
title: Microsoft Windows Installer 后置链接漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: microsoft
product: Windows
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/75O1ZuVmkWiqROqH5ujfBEjBNjG8V1FjXumzdwpHkK5nron95AOwrJam7Q_8wxotQEBKU7Ey1Bb2rLuJZx2qjLnLNlSevTH4Dw
references:
- https://cve.imfht.com/detail/CVE-2025-33075
- https://cve.imfht.com/detail/CVE-2025-21373
- https://support.microsoft.com/zh-cn/topic/ms15-074-windows-installer-%E6%9C%8D%E5%8A%A1%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E7%89%B9%E6%9D%83%E6%8F%90%E5%8D%87-2015-%E5%B9%B4-7-%E6%9C%88-14-%E6%97%A5-f8098b21-9ab7-a0a6-bddb-a287351f4665
- https://zhuanlan.zhihu.com/p/443709667
- https://www.secrss.com/articles/77496
- https://it.ruc.edu.cn/wlaq/fb93492b60e74fb29ade63065608acd2.htm
- https://www.4hou.com/posts/EW6k
- https://vulners.com/cve/CVE-2025-60710
- https://blog.0patch.com/2024/10/micropatches-for-windows-installer.html
- https://cve.imfht.com/poc_detail/bba7fa14e027f7a34c0aac7a4365bd9b043d2004?lang=en
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-21373
- https://www.connectwise.com/resources/windows-installer-elevation-of-privilege-vulnerability
- https://blog.talosintelligence.com/2021/11/attackers-exploiting-zero-day.html
- https://blog.doyensec.com/2023/03/21/windows-installer.html
---

# Microsoft Windows Installer 后置链接漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/75O1ZuVmkWiqROqH5ujfBEjBNjG8V1FjXumzdwpHkK5nron95AOwrJam7Q_8wxotQEBKU7Ey1Bb2rLuJZx2qjLnLNlSevTH4Dw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Windows
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows Installer是美国微软（Microsoft）公司的Windows 操作系统的一个组件。为安装和卸载软件提供了标准基础。 Microsoft Windows Installer存在后置链接漏洞。攻击者利用该漏洞可以提升权限。以下产品和版本受到影响：Windows Server 2012 R2 (Server Core installation),Windows 10 Version 1809 for x64-based Systems,Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 10 for 32-bit Systems,Windows 10 for x64-based Systems,Windows 10 Version 1607 for 32-bit Systems,Windows 10 Version 1607 for x64-based Systems,Windows Server 2016,Windows Server 2016 (Server Core installation),Windows Server 2008 for 32-bit Systems Service Pack 2,Windows Server 2008 for 32-bit Systems Service Pack 2 (Server Core installation),Windows Server 2008 for x64-based Systems Service Pack 2,Windows Server 2008 for x64-based Systems Service Pack 2 (Server Core installation),Windows Server 2008 R2 for x64-based Systems Service Pack 1,Windows Server 2008 R2 for x64-based Systems Service Pack 1 (Server Core installation),Windows Server 2012,Windows Server 2012 (Server Core installation),Windows Server 2012 R2,Windows 10 Version 1809 for 32-bit Systems。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-33075
- https://cve.imfht.com/detail/CVE-2025-21373
- https://support.microsoft.com/zh-cn/topic/ms15-074-windows-installer-%E6%9C%8D%E5%8A%A1%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E7%89%B9%E6%9D%83%E6%8F%90%E5%8D%87-2015-%E5%B9%B4-7-%E6%9C%88-14-%E6%97%A5-f8098b21-9ab7-a0a6-bddb-a287351f4665
- https://zhuanlan.zhihu.com/p/443709667
- https://www.secrss.com/articles/77496
- https://it.ruc.edu.cn/wlaq/fb93492b60e74fb29ade63065608acd2.htm
- https://www.4hou.com/posts/EW6k
- https://vulners.com/cve/CVE-2025-60710
- https://blog.0patch.com/2024/10/micropatches-for-windows-installer.html
- https://cve.imfht.com/poc_detail/bba7fa14e027f7a34c0aac7a4365bd9b043d2004?lang=en
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-21373
- https://www.connectwise.com/resources/windows-installer-elevation-of-privilege-vulnerability
- https://blog.talosintelligence.com/2021/11/attackers-exploiting-zero-day.html
- https://blog.doyensec.com/2023/03/21/windows-installer.html
