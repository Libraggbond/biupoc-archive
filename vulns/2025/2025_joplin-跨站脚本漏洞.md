---
title: Joplin 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: ''
product: Joplin
published: '2025-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FSnCnd4E8Yed3D8wp2om_BlrFnk4Ltq_ZalvD1rHuywoXBLeTlZ-hYtW3HceZIY-FduqNw
references:
- https://cve.imfht.com/detail/CVE-2025-24028
- https://avd.aliyun.com/detail?id=AVD-2023-37898
- https://www.knowsafe.com/ti/info/0/993232
- https://github.com/laurent22/joplin/security/advisories/GHSA-5w3c-wph9-hq92
- https://nvd.nist.gov/vuln/detail/CVE-2024-40643
- https://www.sentinelone.com/vulnerability-database/cve-2025-24028/
- https://github.com/laurent22/joplin/security/advisories/GHSA-phj8-2p6x-hq5r
- https://www.exploit-db.com/exploits/49024
- https://github.com/laurent22/joplin/security/advisories/GHSA-hff8-hjwv-j9q7
- https://nvd.nist.gov/vuln/detail/CVE-2023-37898
---

# Joplin 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FSnCnd4E8Yed3D8wp2om_BlrFnk4Ltq_ZalvD1rHuywoXBLeTlZ-hYtW3HceZIY-FduqNw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：Joplin
- **收录日期**：2025-02-10
- **PoC 状态**：Not yet public

## 描述

Joplin是Laurent Cozic个人开发者的一款开源的笔记和待办事项应用程序。 Joplin存在跨站脚本漏洞，该漏洞源于添加笔记标题时未转义HTML实体，并且缺少严格的Content-Security-Policy，导致可执行任意JavaScript和代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-24028
- https://avd.aliyun.com/detail?id=AVD-2023-37898
- https://www.knowsafe.com/ti/info/0/993232
- https://github.com/laurent22/joplin/security/advisories/GHSA-5w3c-wph9-hq92
- https://nvd.nist.gov/vuln/detail/CVE-2024-40643
- https://www.sentinelone.com/vulnerability-database/cve-2025-24028/
- https://github.com/laurent22/joplin/security/advisories/GHSA-phj8-2p6x-hq5r
- https://www.exploit-db.com/exploits/49024
- https://github.com/laurent22/joplin/security/advisories/GHSA-hff8-hjwv-j9q7
- https://nvd.nist.gov/vuln/detail/CVE-2023-37898
