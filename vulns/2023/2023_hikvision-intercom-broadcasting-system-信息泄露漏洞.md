---
title: Hikvision Intercom Broadcasting System 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: 海康威视
product: Hikvision Intercom Broadcasting System
published: '2023-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-9A3bdgMEaGR7AnyTj9Mz5pFT_Pk5KNzpLmEHZgHMEBUsJ-FwkXbgQVyzY0BEUAY-GCsjn1_RCuhZR2X1goiNtV1QKjbjTOfpCaYY8DRIBdYC8Hv
references:
- https://stack.chaitin.com/vuldb/detail/472f61a3-f0a7-4e63-ac22-480f00ea7f2a
- https://cve.imfht.com/product/Intercom%20Broadcasting%20System
- https://www.nsfocus.net/vulndb/92116
- https://cve.imfht.com/detail/CVE-2023-6894?lang=en
- https://github.com/advisories/GHSA-rqwp-xvwq-8fm2
- https://vuldb.com/vuln/248253
- https://inthewild.io/vuln/CVE-2023-6894
---

# Hikvision Intercom Broadcasting System 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-9A3bdgMEaGR7AnyTj9Mz5pFT_Pk5KNzpLmEHZgHMEBUsJ-FwkXbgQVyzY0BEUAY-GCsjn1_RCuhZR2X1goiNtV1QKjbjTOfpCaYY8DRIBdYC8Hv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Hikvision Intercom Broadcasting System
- **收录日期**：2023-12-18
- **PoC 状态**：Not yet public

## 描述

海康威视对讲广播系统3.0.3_20201113_RELEASE(HIK)存在漏洞。 它已被归类为有问题的。 这会影响组件日志文件处理程序的文件 access/html/system.html 的未知部分。 操纵导致信息泄露。 该漏洞已向公众披露并可能被使用。 升级到4.1.0版本可以解决这个问题。 建议升级受影响的组件。 该漏洞分配了标识符 VDB-248253。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/472f61a3-f0a7-4e63-ac22-480f00ea7f2a
- https://cve.imfht.com/product/Intercom%20Broadcasting%20System
- https://www.nsfocus.net/vulndb/92116
- https://cve.imfht.com/detail/CVE-2023-6894?lang=en
- https://github.com/advisories/GHSA-rqwp-xvwq-8fm2
- https://vuldb.com/vuln/248253
- https://inthewild.io/vuln/CVE-2023-6894
