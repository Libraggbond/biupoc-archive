---
title: PHPGurukul User Registration & Login and User Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Gin
published: '2025-07-16 00:07:14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/63Qjto5zZFAaIXVmpmGrzxvE9Ed9vym2pBTeXGulhhOgc6BvvPYDEtgg3aqM7goTOsI_eItUOdWV8UHbvFYNVoz3CeD-l6kcXUQUSn1Lsy1KGsKYRp0JA0hZHQ_ZjuFRbQ
references:
- https://avd.aliyun.com/detail?id=AVD-2023-40852
- https://www.knowsafe.com/ti/info/0/994398
- https://github.com/advisories/GHSA-xhx8-v4wm-937m
- https://www.knowsafe.com/ti/info/0/991094
- https://nvd.nist.gov/vuln/detail/CVE-2024-48282
- https://vuldb.com/?id.286190
- https://github.com/m14r41/Writeups/blob/main/CVE/phpGurukul/User%20Registration%20%26%20Login%20and%20User%20Management%20System%20With%20admin%20panel/SQL%20Injection%20-%20Forget%20Password.md
- https://www.exploit-db.com/exploits/51695
- https://github.com/advisories/GHSA-55qg-f678-jcg9
- https://vuldb.com/submit/613920
---

# PHPGurukul User Registration & Login and User Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/63Qjto5zZFAaIXVmpmGrzxvE9Ed9vym2pBTeXGulhhOgc6BvvPYDEtgg3aqM7goTOsI_eItUOdWV8UHbvFYNVoz3CeD-l6kcXUQUSn1Lsy1KGsKYRp0JA0hZHQ_ZjuFRbQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Gin
- **收录日期**：2025-07-16 00:07:14
- **PoC 状态**：Not yet public

## 描述

PHPGurukul User Registration & Login and User Management System是PHPGurukul公司的一个用户注册登录及用户管理系统。 PHPGurukul User Registration & Login and User Management System 3.3版本存在注入漏洞，该漏洞源于对文件/admin/user-profile.php中参数uid的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-40852
- https://www.knowsafe.com/ti/info/0/994398
- https://github.com/advisories/GHSA-xhx8-v4wm-937m
- https://www.knowsafe.com/ti/info/0/991094
- https://nvd.nist.gov/vuln/detail/CVE-2024-48282
- https://vuldb.com/?id.286190
- https://github.com/m14r41/Writeups/blob/main/CVE/phpGurukul/User%20Registration%20%26%20Login%20and%20User%20Management%20System%20With%20admin%20panel/SQL%20Injection%20-%20Forget%20Password.md
- https://www.exploit-db.com/exploits/51695
- https://github.com/advisories/GHSA-55qg-f678-jcg9
- https://vuldb.com/submit/613920
