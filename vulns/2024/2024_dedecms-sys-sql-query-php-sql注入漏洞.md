---
title: DeDecms sys_sql_query.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: dedecms
product: DedeCMS
published: '2024-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DPG1axrmz0KpJA7HaXpU1z4MxQ4I6MGS606QXauT13x2q7OnMu2HrRBSn7Rv0ME6wkMLeQsG4f333cQYctJykHb5
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-27733
- https://www.cvedetails.com/cve/CVE-2023-27733/
- https://github.com/advisories/GHSA-7r5m-2rp9-gxvf
- https://www.secevery.com/toBugInfo?id=1871751443688243201
- https://sha999-crypto.github.io/2023/02/28/Dedecms%20background%20SQL%20injection%20vulnerability/
- https://www.aliyun.com/sswb/626463.html
- https://help.dedecms.com/changelog/earlier.html
- https://vulmon.com/searchpage?q=Dedecms%20Dedecms%205.7.106&sortby=byriskscore
- https://app.opencve.io/cve/?vendor=dedecms&page=4
- https://pentest-tools.com/vulnerabilities-exploits/dedecms-57107-multiple-vulnerabilities_19280
---

# DeDecms sys_sql_query.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DPG1axrmz0KpJA7HaXpU1z4MxQ4I6MGS606QXauT13x2q7OnMu2HrRBSn7Rv0ME6wkMLeQsG4f333cQYctJykHb5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：DedeCMS
- **收录日期**：2024-12-25
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-27733
- https://www.cvedetails.com/cve/CVE-2023-27733/
- https://github.com/advisories/GHSA-7r5m-2rp9-gxvf
- https://www.secevery.com/toBugInfo?id=1871751443688243201
- https://sha999-crypto.github.io/2023/02/28/Dedecms%20background%20SQL%20injection%20vulnerability/
- https://www.aliyun.com/sswb/626463.html
- https://help.dedecms.com/changelog/earlier.html
- https://vulmon.com/searchpage?q=Dedecms%20Dedecms%205.7.106&sortby=byriskscore
- https://app.opencve.io/cve/?vendor=dedecms&page=4
- https://pentest-tools.com/vulnerabilities-exploits/dedecms-57107-multiple-vulnerabilities_19280
