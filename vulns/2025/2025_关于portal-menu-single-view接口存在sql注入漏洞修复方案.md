---
title: 关于portal-menu-single-view接口存在sql注入漏洞修复方案
cve: ''
severity: 高危
type: ''
vendor: ''
product: portal-menu-single-view
published: '2025-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gu53_INI-U61zexUlnGGFnzK2fPJvXDSPmZi9gccbJGcuSRXT_gLRsLnK_sOf74A8KZch_Ct8atNE7JE18pwK4MGv-hrbsHz77u0alRXiJsk0XVn5lxfbp1OeOqZ0PY
references:
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://raw.githubusercontent.com/Mr-xn/Penetration_Testing_POC/master/books/%E5%AE%89%E5%85%A8%E4%BF%AE%E5%A4%8D%E5%BB%BA%E8%AE%AE%E5%8A%A0%E5%9B%BA%E6%96%B9%E6%A1%881.0.pdf
- https://oneuptime.com/blog/post/2026-01-24-fix-sql-injection-vulnerabilities/view
- https://www.acunetix.com/websitesecurity/sql-injection/
- https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/SQL%20Injection/README.md
- https://owasp.org/www-community/attacks/Blind_SQL_Injection
---

# 关于portal-menu-single-view接口存在sql注入漏洞修复方案

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gu53_INI-U61zexUlnGGFnzK2fPJvXDSPmZi9gccbJGcuSRXT_gLRsLnK_sOf74A8KZch_Ct8atNE7JE18pwK4MGv-hrbsHz77u0alRXiJsk0XVn5lxfbp1OeOqZ0PY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：portal-menu-single-view
- **收录日期**：2025-04-26
- **PoC 状态**：Not yet public

## 描述

NCPortal portal/pt/menu/single/view 这个接口存在sql注入漏洞, <span style="color: rgb(48, 49, 51);">利用漏洞可以在目标服务器上执行任意代码，从而窃取服务器敏感信息。</span>

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Mr-xn/Penetration_Testing_POC
- https://raw.githubusercontent.com/Mr-xn/Penetration_Testing_POC/master/books/%E5%AE%89%E5%85%A8%E4%BF%AE%E5%A4%8D%E5%BB%BA%E8%AE%AE%E5%8A%A0%E5%9B%BA%E6%96%B9%E6%A1%881.0.pdf
- https://oneuptime.com/blog/post/2026-01-24-fix-sql-injection-vulnerabilities/view
- https://www.acunetix.com/websitesecurity/sql-injection/
- https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/SQL%20Injection/README.md
- https://owasp.org/www-community/attacks/Blind_SQL_Injection
