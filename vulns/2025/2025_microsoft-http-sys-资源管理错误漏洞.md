---
title: Microsoft HTTP.sys 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: microsoft
product: HTTP
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_FpkBOrFhyBfEkb_XNvabVcqjE19lBx_juYQ3wiKmeYiKLu4SKtDAGFNPD5C5RN9xCd-rkE8DJcNPFr-oHI3HF7JmN5sXg
references:
- https://cve.imfht.com/poc_detail/3356a83e067f91082ddc31f3c9e08110bed35f8e
- https://cve.imfht.com/detail/CVE-2021-31166
- https://stack.chaitin.com/vuldb/detail/dbb6ecaa-2e7f-4793-973e-bd11767e147c
- https://support.microsoft.com/zh-cn/topic/ms15-034-http-sys-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-e8755c1e-c5a8-fa75-c7b1-32087b127850
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-034
- https://nvd.nist.gov/vuln/detail/cve-2015-1635
- https://www.cnblogs.com/qingjiawen/p/17881354.html
- https://cloud.tencent.com/developer/article/2580354
---

# Microsoft HTTP.sys 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_FpkBOrFhyBfEkb_XNvabVcqjE19lBx_juYQ3wiKmeYiKLu4SKtDAGFNPD5C5RN9xCd-rkE8DJcNPFr-oHI3HF7JmN5sXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：HTTP
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft HTTP.sys是美国微软（Microsoft）公司的一个应用协议。HTTP应用协议。 Microsoft HTTP.sys存在资源管理错误漏洞。攻击者利用该漏洞导致系统拒绝服务。以下产品和版本受到影响：Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 1809 for x64-based Systems,Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025,Windows 10 for 32-bit Systems,Windows 10 for x64-based Systems,Windows 10 Version 1607 for 32-bit Systems,Windows 10 Version 1607 for x64-based Systems,Windows Server 2016,Windows Server 2016 (Server Core installation),Windows Server 2008 for 32-bit Systems Service Pack 2,Windows Server 2008 for 32-bit Systems Service Pack 2 (Server Core installation),Windows Server 2008 for x64-based Systems Service Pack 2,Windows Server 2008 for x64-based Systems Service Pack 2 (Server Core installation),Windows Server 2008 R2 for x64-based Systems Service Pack 1,Windows Server 2008 R2 for x64-based Systems Service Pack 1 (Server Core installation),Windows Server 2012,Windows Server 2012 (Server Core installation),Windows Server 2012 R2,Windows Server 2012 R2 (Server Core installation),Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/poc_detail/3356a83e067f91082ddc31f3c9e08110bed35f8e
- https://cve.imfht.com/detail/CVE-2021-31166
- https://stack.chaitin.com/vuldb/detail/dbb6ecaa-2e7f-4793-973e-bd11767e147c
- https://support.microsoft.com/zh-cn/topic/ms15-034-http-sys-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-e8755c1e-c5a8-fa75-c7b1-32087b127850
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-034
- https://nvd.nist.gov/vuln/detail/cve-2015-1635
- https://www.cnblogs.com/qingjiawen/p/17881354.html
- https://cloud.tencent.com/developer/article/2580354
