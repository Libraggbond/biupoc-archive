---
title: itsourcecode Hostel Management System 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: itsourcecode Hostel Management System
published: '2025-10-02 00:25:57'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eTRWZm6fi2hDFuoDh6IZ03GgwnIslVih9tU6VBEndMII4lkrEFVy8boUmuWlI506cAEWPj9MPsPo875pAQMji9-zym_dzrmcG297WebBIPU
references:
- https://github.com/yihaofuweng/cve/issues/27
- https://www.cvedetails.com/cve/CVE-2025-11119/
- https://vuldb.com/submit/654090
- https://db.gcve.eu/vuln/cve-2025-11119
- https://cve.imfht.com/ti_screenshot/2025-09-23/webpage-2025-09-23T16-33-05.414Z-35ac99d1a84154598c55.pdf
- https://github.com/yihaofuweng/cve/issues/29
- https://app.opencve.io/cve/CVE-2025-11040
- https://cve.circl.lu/vuln/cve-2025-10799
- https://vuldb.com/submit/658744
- https://vuldb.com/submit/654437
- https://www.redpacketsecurity.com/cve-alert-cve-2025-10799-code-projects-hostel-management-system/
- https://db.gcve.eu/search?vendor=code-projects&product=Hostel+Management+System
- https://vuldb.com/vuln/325155
---

# itsourcecode Hostel Management System 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eTRWZm6fi2hDFuoDh6IZ03GgwnIslVih9tU6VBEndMII4lkrEFVy8boUmuWlI506cAEWPj9MPsPo875pAQMji9-zym_dzrmcG297WebBIPU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：itsourcecode Hostel Management System
- **收录日期**：2025-10-02 00:25:57
- **PoC 状态**：Not yet public

## 描述

itsourcecode Hostel Management System是itsourcecode开源的一个宿舍管理系统。 itsourcecode Hostel Management System 1.0版本存在代码注入漏洞，该漏洞源于对文件/justines/index.php中组件POST Request Handler的参数from操作不当，可能导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/yihaofuweng/cve/issues/27
- https://www.cvedetails.com/cve/CVE-2025-11119/
- https://vuldb.com/submit/654090
- https://db.gcve.eu/vuln/cve-2025-11119
- https://cve.imfht.com/ti_screenshot/2025-09-23/webpage-2025-09-23T16-33-05.414Z-35ac99d1a84154598c55.pdf
- https://github.com/yihaofuweng/cve/issues/29
- https://app.opencve.io/cve/CVE-2025-11040
- https://cve.circl.lu/vuln/cve-2025-10799
- https://vuldb.com/submit/658744
- https://vuldb.com/submit/654437
- https://www.redpacketsecurity.com/cve-alert-cve-2025-10799-code-projects-hostel-management-system/
- https://db.gcve.eu/search?vendor=code-projects&product=Hostel+Management+System
- https://vuldb.com/vuln/325155
