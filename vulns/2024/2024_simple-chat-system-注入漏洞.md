---
title: Simple Chat System 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Simple Chat System
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Bd1D4e6szr_h6xOuUWIjU68ycDwKiUVqUTXK90JiTr-YwgBSOvOFRQtW0hg3W3mW_G2JwkAe2RE
references:
- https://www.exploit-db.com/exploits/45684
- https://www.knowsafe.com/ti/info/0/992183
- https://avd.aliyun.com/detail?id=AVD-2026-8125
- https://cve.imfht.com/detail/CVE-2026-8125
- https://www.nsfocus.net/vulndb/80863
- https://vuldb.com/zh/vuln/289772
- https://nvd.nist.gov/vuln/detail/CVE-2024-4972
- https://cve.imfht.com/detail/CVE-2024-13020
- https://avd.aliyun.com/detail?id=AVD-2024-4972
- https://www.tenable.com/cve/CVE-2026-8125
---

# Simple Chat System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bd1D4e6szr_h6xOuUWIjU68ycDwKiUVqUTXK90JiTr-YwgBSOvOFRQtW0hg3W3mW_G2JwkAe2RE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Simple Chat System
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

Simple Chat System是nurhodelta_17个人开发者的一个简单聊天系统。 Simple Chat System 1.0版本存在注入漏洞，该漏洞源于/admin/chatroom.php文件的id参数包含一个SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/45684
- https://www.knowsafe.com/ti/info/0/992183
- https://avd.aliyun.com/detail?id=AVD-2026-8125
- https://cve.imfht.com/detail/CVE-2026-8125
- https://www.nsfocus.net/vulndb/80863
- https://vuldb.com/zh/vuln/289772
- https://nvd.nist.gov/vuln/detail/CVE-2024-4972
- https://cve.imfht.com/detail/CVE-2024-13020
- https://avd.aliyun.com/detail?id=AVD-2024-4972
- https://www.tenable.com/cve/CVE-2026-8125
