---
title: dpanel /api/common/user/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: dpanel
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1rsMrM5CHEZ5J7b7R54Ng2QJ7BCbCMP_inySiidxxARTmwqWHRX5FKLxzLdP1Ti65Ic1OgLJZyaoqsJpzKUiW211xMNlhaJIoVEQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-30206
- https://github.com/advisories/GHSA-j752-cjcj-w847
- https://0x20h.com/p/6fcd.html
- https://www.cnblogs.com/wh03ver/p/18858417
- https://dpanel.cc/
- https://github.com/donknap/dpanel
- https://cve.imfht.com/product/dpanel
- https://www.ameeba.com/blog/cve-2025-30206-hardcoded-jwt-secret-exploitation-in-dpanel-docker-management-system/
---

# dpanel /api/common/user/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1rsMrM5CHEZ5J7b7R54Ng2QJ7BCbCMP_inySiidxxARTmwqWHRX5FKLxzLdP1Ti65Ic1OgLJZyaoqsJpzKUiW211xMNlhaJIoVEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：dpanel
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

dpanel 存在默认口令漏洞，攻击者可以通过默认凭证（如 admin:admin）登录系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-30206
- https://github.com/advisories/GHSA-j752-cjcj-w847
- https://0x20h.com/p/6fcd.html
- https://www.cnblogs.com/wh03ver/p/18858417
- https://dpanel.cc/
- https://github.com/donknap/dpanel
- https://cve.imfht.com/product/dpanel
- https://www.ameeba.com/blog/cve-2025-30206-hardcoded-jwt-secret-exploitation-in-dpanel-docker-management-system/
