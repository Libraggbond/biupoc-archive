---
title: cool-admin-java 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Java
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2gos6TVzkJA66Gnstt74LZn823dipy5zGa8wlqddeT5pU8cssmdq0z-T7FrqRqDqgTHulvpCh9DZn5lz5g
references:
- https://www.knowsafe.com/ti/info/0/993323
- https://vuldb.com/zh/vuln/295138
- https://nvd.nist.gov/vuln/detail/CVE-2024-57409
- https://cve.imfht.com/detail/CVE-2024-57409
- https://github.com/advisories/GHSA-3g5r-c4ph-rc9c
- https://access.redhat.com/security/cve/cve-2024-57409
- https://avd.aliyun.com/detail?id=AVD-2024-57408
---

# cool-admin-java 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2gos6TVzkJA66Gnstt74LZn823dipy5zGa8wlqddeT5pU8cssmdq0z-T7FrqRqDqgTHulvpCh9DZn5lz5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Java
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

cool-admin-java是COOL个人开发者的一个后台权限管理框架。 cool-admin-java v1.0版本存在跨站脚本漏洞。攻击者利用该漏洞可以通过向internet pictures字段注入特制有效载荷来执行任意 Web 脚本或 HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/993323
- https://vuldb.com/zh/vuln/295138
- https://nvd.nist.gov/vuln/detail/CVE-2024-57409
- https://cve.imfht.com/detail/CVE-2024-57409
- https://github.com/advisories/GHSA-3g5r-c4ph-rc9c
- https://access.redhat.com/security/cve/cve-2024-57409
- https://avd.aliyun.com/detail?id=AVD-2024-57408
