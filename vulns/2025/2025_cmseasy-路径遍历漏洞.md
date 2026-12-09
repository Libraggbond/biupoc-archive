---
title: CmsEasy 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: CmsEasy
published: '2025-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FMgi8qSdxuOjlOlHPTb-rQBmp-jQ_4dwCZ61nIChPlX4PgeHmZrDXT5ftgEhmtohECHB
references:
- https://avd.aliyun.com/detail?id=AVD-2021-42643
- https://cve.imfht.com/detail/CVE-2025-1336
- https://stack.chaitin.com/vuldb/detail/37c310d2-2c3a-4b18-8449-02fd3d2ec0e1
- https://www.knowsafe.com/ti/info/0/993506
- https://avd.aliyun.com/detail?id=AVD-2025-1335
- https://nvd.nist.gov/vuln/detail/CVE-2025-1335
- https://nvd.nist.gov/vuln/detail/CVE-2025-1336
- https://avd.aliyun.com/detail?id=AVD-2023-34880
- https://cve.imfht.com/detail/CVE-2025-1106
- https://vuldb.com/?id.295950
---

# CmsEasy 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FMgi8qSdxuOjlOlHPTb-rQBmp-jQ_4dwCZ61nIChPlX4PgeHmZrDXT5ftgEhmtohECHB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：CmsEasy
- **收录日期**：2025-02-09
- **PoC 状态**：Not yet public

## 描述

CmsEasy是中国九州易通（CmsEasy）公司的一套用于创建响应式网站的内容管理系统（CMS）。 CmsEasy 7.7.7.9版本存在路径遍历漏洞，该漏洞源于库lib/admin/database_admin.php的函数deletedir_action/restore_action会导致路径遍历漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2021-42643
- https://cve.imfht.com/detail/CVE-2025-1336
- https://stack.chaitin.com/vuldb/detail/37c310d2-2c3a-4b18-8449-02fd3d2ec0e1
- https://www.knowsafe.com/ti/info/0/993506
- https://avd.aliyun.com/detail?id=AVD-2025-1335
- https://nvd.nist.gov/vuln/detail/CVE-2025-1335
- https://nvd.nist.gov/vuln/detail/CVE-2025-1336
- https://avd.aliyun.com/detail?id=AVD-2023-34880
- https://cve.imfht.com/detail/CVE-2025-1106
- https://vuldb.com/?id.295950
