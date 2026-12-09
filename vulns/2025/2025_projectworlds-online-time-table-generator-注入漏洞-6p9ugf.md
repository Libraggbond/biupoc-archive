---
title: Projectworlds Online Time Table Generator 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Projectworlds Online Time Table Generator
published: '2025-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6p9UGf3q1ZP4BJcnqQgFrtY85qVqB7b6wn0_AjIJk7xGqHHbZn7kgRU0h1k9lN_DhhMmoXb5QJ0RMPv8x2qmuXeabZdoXHIiM4Yzoksk
references:
- https://avd.aliyun.com/detail?id=AVD-2024-0730
- https://vuldb.com/zh/?id.300676
- https://vulners.com/cve/CVE-2025-5008
- https://github.com/jadu101/CVE/blob/main/project_worlds_online_time_table_generator_add_department_sqli.md
- https://github.com/advisories/GHSA-qf7m-f2xr-jqxg
- https://avd.aliyun.com/product?prod=online_time_table_generator&page=-37
- https://vuldb.com/?id.302103
- https://github.com/huangyi234/CVE/issues/4
- https://github.com/advisories/GHSA-q953-x475-mh65
- https://vuldb.com/?id.302104
- https://www.cvedetails.com/version/1753374/Projectworlds-Online-Time-Table-Generator-1.0.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-2660
- https://nvd.nist.gov/vuln/detail/CVE-2025-2659
- https://www.sentinelone.com/vulnerability-database/cve-2024-0730/
- https://app.opencve.io/cve/?page=4&vendor=projectworlds
---

# Projectworlds Online Time Table Generator 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6p9UGf3q1ZP4BJcnqQgFrtY85qVqB7b6wn0_AjIJk7xGqHHbZn7kgRU0h1k9lN_DhhMmoXb5QJ0RMPv8x2qmuXeabZdoXHIiM4Yzoksk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Projectworlds Online Time Table Generator
- **收录日期**：2025-05-24
- **PoC 状态**：Not yet public

## 描述

Projectworlds Online Time Table Generator是印度Projectworlds公司的一个在线时间表生成器。 projectworlds Online Time Table Generator 1.0版本存在注入漏洞，该漏洞源于文件/admin/add_teacher.php对参数e处理不当，可能导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-0730
- https://vuldb.com/zh/?id.300676
- https://vulners.com/cve/CVE-2025-5008
- https://github.com/jadu101/CVE/blob/main/project_worlds_online_time_table_generator_add_department_sqli.md
- https://github.com/advisories/GHSA-qf7m-f2xr-jqxg
- https://avd.aliyun.com/product?prod=online_time_table_generator&page=-37
- https://vuldb.com/?id.302103
- https://github.com/huangyi234/CVE/issues/4
- https://github.com/advisories/GHSA-q953-x475-mh65
- https://vuldb.com/?id.302104
- https://www.cvedetails.com/version/1753374/Projectworlds-Online-Time-Table-Generator-1.0.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-2660
- https://nvd.nist.gov/vuln/detail/CVE-2025-2659
- https://www.sentinelone.com/vulnerability-database/cve-2024-0730/
- https://app.opencve.io/cve/?page=4&vendor=projectworlds
