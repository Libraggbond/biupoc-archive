---
title: Moodle LMS Jmol插件路径遍历
cve: ''
severity: 高危
type: 目录遍历
vendor: ''
product: Moodle LMS
published: '2026-03-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Pk3YdNP-vgeZ_QdT3eDnk3_tvTq9lPW1acfWBc_oqRHJGBKt1ISAE86vLkHb8BDiDelvEYQ8vwkY6A
references:
- https://avd.aliyun.com/detail?id=AVD-2025-34031
- https://www.nsfocus.net/vulndb/119636
- https://vulncheck.com/advisories/moodle-lms-jmol-plugin-path-traversal
- https://nvd.nist.gov/vuln/detail/CVE-2025-34031
- https://github.com/advisories/GHSA-mf8r-552p-3grv
- https://access.redhat.com/security/cve/cve-2025-34031
- https://www.exploit-db.com/exploits/46881
- https://dionach.com/moodle-jmol-plugin-multiple-vulnerabilities/
- https://beaglesecurity.com/blog/vulnerability/moodle-filter-jmol-lfi.html
---

# Moodle LMS Jmol插件路径遍历

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Pk3YdNP-vgeZ_QdT3eDnk3_tvTq9lPW1acfWBc_oqRHJGBKt1ISAE86vLkHb8BDiDelvEYQ8vwkY6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Moodle LMS
- **收录日期**：2026-03-10
- **PoC 状态**：Not yet public

## 描述

在 Moodle LMS Jmol 插件版本 6.1 及之前版本中，存在一个路径遍历漏洞，该漏洞存在于 jsmol.php中的查询参数中。脚本直接将用户输入传递给 file_get_contents()函数，而没有进行适当的验证。这使得攻击者可以通过构造恶意查询值来从服务器文件系统读取任意文件。这种漏洞无需身份验证即可利用，并可能暴露敏感配置数据，包括数据库凭据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-34031
- https://www.nsfocus.net/vulndb/119636
- https://vulncheck.com/advisories/moodle-lms-jmol-plugin-path-traversal
- https://nvd.nist.gov/vuln/detail/CVE-2025-34031
- https://github.com/advisories/GHSA-mf8r-552p-3grv
- https://access.redhat.com/security/cve/cve-2025-34031
- https://www.exploit-db.com/exploits/46881
- https://dionach.com/moodle-jmol-plugin-multiple-vulnerabilities/
- https://beaglesecurity.com/blog/vulnerability/moodle-filter-jmol-lfi.html
