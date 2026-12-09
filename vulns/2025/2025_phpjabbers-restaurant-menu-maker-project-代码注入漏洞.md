---
title: PHPJABBERS Restaurant Menu Maker Project 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: PHPJABBERS Restaurant Menu Maker Project
published: '2025-09-26 00:04:40'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CnOoLW17YNxj1__nB_V9LvGkBVqBA-VeuN_DFhzj3TLkdCrBEPSoZSe-1NYAhDQ9Uqb41xR6dUYavxRVTA7ZWs41lkX-cMa0ugtL7OBwiA9kbMcIOLc
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-10827
- https://www.cve.org/CVERecord?id=CVE-2025-10827
- https://github.com/advisories/GHSA-34wf-3773-f66q
- https://vuldb.com/vuln/325184
- https://cve.imfht.com/product/Restaurant%20Menu%20Maker?lang=en
- https://devhub.checkmarx.com/cve-details/cve-2025-10827/
- https://www.kodemsecurity.com/cve-database/cve-2025-10827
---

# PHPJABBERS Restaurant Menu Maker Project 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CnOoLW17YNxj1__nB_V9LvGkBVqBA-VeuN_DFhzj3TLkdCrBEPSoZSe-1NYAhDQ9Uqb41xR6dUYavxRVTA7ZWs41lkX-cMa0ugtL7OBwiA9kbMcIOLc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：PHPJABBERS Restaurant Menu Maker Project
- **收录日期**：2025-09-26 00:04:40
- **PoC 状态**：Not yet public

## 描述

PHPJABBERS Restaurant Menu Maker Project是PHPJABBERS开源的一个菜单制作项目。 PHPJABBERS Restaurant Menu Maker Project 1.1及之前版本存在代码注入漏洞，该漏洞源于对文件/preview.php中参数theme的错误操作，可能导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-10827
- https://www.cve.org/CVERecord?id=CVE-2025-10827
- https://github.com/advisories/GHSA-34wf-3773-f66q
- https://vuldb.com/vuln/325184
- https://cve.imfht.com/product/Restaurant%20Menu%20Maker?lang=en
- https://devhub.checkmarx.com/cve-details/cve-2025-10827/
- https://www.kodemsecurity.com/cve-database/cve-2025-10827
