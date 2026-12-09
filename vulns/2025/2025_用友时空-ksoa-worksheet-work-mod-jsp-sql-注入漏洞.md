---
title: 用友时空-KSOA /worksheet/work_mod.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友时空
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_cNrduQIhPrDAk94MYUgmyeek1W0jOC8a_fb5N-I1i9Mc5l0bykbkRynImLSaM55bkrSnBjTjVFZY5_Cwp6VjqJAjcH3TlCHdsbDpkCbXHYJ
references:
- https://avd.aliyun.com/detail?id=AVD-2026-1123
- https://cve.imfht.com/detail/CVE-2026-1123
- https://www.knowsafe.com/ti/info/0/1004849
- https://cve.imfht.com/detail/CVE-2026-1123?lang=en
---

# 用友时空-KSOA /worksheet/work_mod.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_cNrduQIhPrDAk94MYUgmyeek1W0jOC8a_fb5N-I1i9Mc5l0bykbkRynImLSaM55bkrSnBjTjVFZY5_Cwp6VjqJAjcH3TlCHdsbDpkCbXHYJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友时空
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

用友时空-KSOA系统的work_mod.jsp页面存在SQL时间盲注漏洞，攻击者可通过构造恶意id参数注入SQL语句，利用WAITFOR DELAY实现时间延迟，获取数据库敏感信息，进一步可能导致系统被入侵控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2026-1123
- https://cve.imfht.com/detail/CVE-2026-1123
- https://www.knowsafe.com/ti/info/0/1004849
- https://cve.imfht.com/detail/CVE-2026-1123?lang=en
