---
title: Microsoft Windows Shell 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: microsoft
product: Windows
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zzVRlsY6SgJ2rOncb6cjLnT4BoBy4Muy4gCb4lFoH-wOyPmcF1nPdHyY6GUa-nQY4IXAtVJJ620E76hS9yH0w2dUv_ispKW_dYru
references:
- https://cve.imfht.com/detail/CVE-2025-62565
- https://www.huorong.cn/document/tech/leak_report/1956
- https://zhuanlan.zhihu.com/p/2028045441984395236
- https://cve.imfht.com/detail/CVE-2026-26165
- https://blog.csdn.net/Dalock/article/details/146438103
- https://www.secrss.com/articles/77496
- https://www.cnnvd.org.cn/home/globalSearch?keyword=CVE-2025-2772
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-27729
- https://vulners.com/cve/CVE-2025-27729
- https://thehackernews.com/2026/04/microsoft-confirms-active-exploitation.html
---

# Microsoft Windows Shell 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zzVRlsY6SgJ2rOncb6cjLnT4BoBy4Muy4gCb4lFoH-wOyPmcF1nPdHyY6GUa-nQY4IXAtVJJ620E76hS9yH0w2dUv_ispKW_dYru) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Windows
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows Shell是美国微软（Microsoft）公司的Windows操作系统的图形用户界面。Windows shell易于识别的元素包括桌面、任务栏、开始菜单、任务切换器和自动播放等特征。在某些版本的Windows上，还包括Flip 3D和魅力等功能。 Microsoft Windows Shell存在资源管理错误漏洞。攻击者利用该漏洞可以远程执行代码。以下产品和版本受到影响：Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-62565
- https://www.huorong.cn/document/tech/leak_report/1956
- https://zhuanlan.zhihu.com/p/2028045441984395236
- https://cve.imfht.com/detail/CVE-2026-26165
- https://blog.csdn.net/Dalock/article/details/146438103
- https://www.secrss.com/articles/77496
- https://www.cnnvd.org.cn/home/globalSearch?keyword=CVE-2025-2772
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-27729
- https://vulners.com/cve/CVE-2025-27729
- https://thehackernews.com/2026/04/microsoft-confirms-active-exploitation.html
