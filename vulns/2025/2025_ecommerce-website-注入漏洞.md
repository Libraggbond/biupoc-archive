---
title: Ecommerce-Website 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Ecommerce-Website
published: '2025-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3HZWz57nSsZuR-s2iGlBvUnRczF8HnF__HdH9N2_BrM6z4q691v3sghkAKi6EIddFWgbXzlvmQ
references:
- https://cve.circl.lu/vuln/cnvd-2025-23964
- https://www.knowsafe.com/ti/info/0/994138
- https://blog.csdn.net/qq_23003811/article/details/140838022
- https://cve.circl.lu/vuln/cnvd-2025-23962
- https://www.knowsafe.com/ti/info/0/988093
- https://vulnerability.circl.lu/vuln/cve-2025-11037
- https://avd.aliyun.com/detail?id=AVD-2022-27346
- https://medium.com/@ananda.krishnanprofficial/how-i-identified-a-sql-injection-vulnerability-in-an-e-commerce-website-b19aa43777d8
- https://github.com/h4md153v63n/CVEs/blob/main/E-Commerce_Website/E-Commerce%20Website%20-%20SQL%20Injection%202.md
- https://www.sentinelone.com/vulnerability-database/cve-2025-2036/
- https://dbugs.ptsecurity.com/vulnerability/PT-2026-40900
- https://access.redhat.com/security/cve/cve-2024-44652
- https://cve.imfht.com/detail/CVE-2024-4069?lang=en
- https://www.sentinelone.com/vulnerability-database/cve-2024-2351/
---

# Ecommerce-Website 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3HZWz57nSsZuR-s2iGlBvUnRczF8HnF__HdH9N2_BrM6z4q691v3sghkAKi6EIddFWgbXzlvmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Ecommerce-Website
- **收录日期**：2025-03-09
- **PoC 状态**：Not yet public

## 描述

Ecommerce-Website是完整的电子商务网站，带有使用 PHP 和 MySql 构建的管理面板。 Ecommerce-Website 1.0版本存在注入漏洞，该漏洞源于对参数pro_id的错误操作会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.circl.lu/vuln/cnvd-2025-23964
- https://www.knowsafe.com/ti/info/0/994138
- https://blog.csdn.net/qq_23003811/article/details/140838022
- https://cve.circl.lu/vuln/cnvd-2025-23962
- https://www.knowsafe.com/ti/info/0/988093
- https://vulnerability.circl.lu/vuln/cve-2025-11037
- https://avd.aliyun.com/detail?id=AVD-2022-27346
- https://medium.com/@ananda.krishnanprofficial/how-i-identified-a-sql-injection-vulnerability-in-an-e-commerce-website-b19aa43777d8
- https://github.com/h4md153v63n/CVEs/blob/main/E-Commerce_Website/E-Commerce%20Website%20-%20SQL%20Injection%202.md
- https://www.sentinelone.com/vulnerability-database/cve-2025-2036/
- https://dbugs.ptsecurity.com/vulnerability/PT-2026-40900
- https://access.redhat.com/security/cve/cve-2024-44652
- https://cve.imfht.com/detail/CVE-2024-4069?lang=en
- https://www.sentinelone.com/vulnerability-database/cve-2024-2351/
