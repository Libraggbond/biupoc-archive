---
title: SourceCodester Client Database Management System 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: SourceCodester Client Database Management System
published: '2025-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P5pyMUWAzD2hLmoosBOJ1H54DkOj8eg9lz7Ozp5Qocvh3g7jWUHisPJ4Qf7EsLs-CJqkPd294u3TQU1smNNPjzTa0IN8ofsnxlJlCu4aNASfFnE
references:
- https://avd.aliyun.com/detail?id=AVD-2025-46189
- https://avd.aliyun.com/detail?id=AVD-2025-46192
- https://github.com/laifeng-boy/cve/issues/5
- https://vulners.com/cve/CVE-2025-4924
- https://www.ameeba.com/blog/cve-2025-46189-sql-injection-vulnerability-in-sourcecodester-client-database-management-system-1-0/
- https://vuldb.com/vuln/312635
- https://github.com/advisories/GHSA-pj3j-8874-c986
- https://nvd.nist.gov/vuln/detail/CVE-2025-14885
- https://www.sourcecodester.com/php/17514/client-database-management-system.html
---

# SourceCodester Client Database Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P5pyMUWAzD2hLmoosBOJ1H54DkOj8eg9lz7Ozp5Qocvh3g7jWUHisPJ4Qf7EsLs-CJqkPd294u3TQU1smNNPjzTa0IN8ofsnxlJlCu4aNASfFnE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：SourceCodester Client Database Management System
- **收录日期**：2025-05-24
- **PoC 状态**：Not yet public

## 描述

SourceCodester Client Database Management System是SourceCodester开源的一个客户端数据库管理系统。 SourceCodester Client Database Management System 1.0版本存在注入漏洞，该漏洞源于文件/user_proposal_update_order.php对参数order_id处理不当，可能导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-46189
- https://avd.aliyun.com/detail?id=AVD-2025-46192
- https://github.com/laifeng-boy/cve/issues/5
- https://vulners.com/cve/CVE-2025-4924
- https://www.ameeba.com/blog/cve-2025-46189-sql-injection-vulnerability-in-sourcecodester-client-database-management-system-1-0/
- https://vuldb.com/vuln/312635
- https://github.com/advisories/GHSA-pj3j-8874-c986
- https://nvd.nist.gov/vuln/detail/CVE-2025-14885
- https://www.sourcecodester.com/php/17514/client-database-management-system.html
