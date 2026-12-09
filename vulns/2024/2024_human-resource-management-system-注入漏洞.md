---
title: Human Resource Management System 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Human Resource Management System
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4gMXjBF0aZplQG-sIGaZUeXG6uBucl70XDp_gu7bhWjRx9B9_Y3Xai1wzv8YQ59Do0ofwoPYsS4QpnhPRA3f6Fn7oWi4tA
references:
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B3%9B%E5%BE%AEHrmService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://stack.chaitin.com/vuldb/detail/2278d24c-2473-4c3b-827e-5b5b7e95cbb9
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://blog.csdn.net/qq_40550150/article/details/137384668
- https://ddpoc.com/DVB-2024-7965.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3loadtree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdo60
- https://cn-sec.com/archives/2269222.html
- https://zone.ci/vulns/ys/358421.html
- https://www.cnblogs.com/0day-li/p/14637680.html
- https://www.exploit-db.com/exploits/51877
- https://nvd.nist.gov/vuln/detail/CVE-2025-40682
- https://www.exploit-db.com/exploits/51125
- https://www.sentinelone.com/vulnerability-database/cve-2024-13006/
- https://nvd.nist.gov/vuln/detail/CVE-2023-3391
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-hrm-lite-human-resource-management-system/wp-hrm-lite-11-unauthenticated-sql-injection
---

# Human Resource Management System 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4gMXjBF0aZplQG-sIGaZUeXG6uBucl70XDp_gu7bhWjRx9B9_Y3Xai1wzv8YQ59Do0ofwoPYsS4QpnhPRA3f6Fn7oWi4tA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Human Resource Management System
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

Human Resource Management System是maverickosama个人开发者的一个人力资源管理系统。 Human Resource Management System 1.0版本存在注入漏洞，该漏洞源于/employeeview.php文件的search参数包含一个SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B3%9B%E5%BE%AEHrmService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://stack.chaitin.com/vuldb/detail/2278d24c-2473-4c3b-827e-5b5b7e95cbb9
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://blog.csdn.net/qq_40550150/article/details/137384668
- https://ddpoc.com/DVB-2024-7965.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3loadtree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdo60
- https://cn-sec.com/archives/2269222.html
- https://zone.ci/vulns/ys/358421.html
- https://www.cnblogs.com/0day-li/p/14637680.html
- https://www.exploit-db.com/exploits/51877
- https://nvd.nist.gov/vuln/detail/CVE-2025-40682
- https://www.exploit-db.com/exploits/51125
- https://www.sentinelone.com/vulnerability-database/cve-2024-13006/
- https://nvd.nist.gov/vuln/detail/CVE-2023-3391
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-hrm-lite-human-resource-management-system/wp-hrm-lite-11-unauthenticated-sql-injection
