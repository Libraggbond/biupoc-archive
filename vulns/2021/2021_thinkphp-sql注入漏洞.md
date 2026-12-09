---
title: ThinkPHP SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: php
product: PHP
published: '2021-03-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q5nXWq6HROXuCBmOCgBnx2BP6uiB6E7fQABuqR-vm4syuCim89KGwIVqK2Pdxk92Nw
references:
- https://www.cnblogs.com/h1ck0r/p/17826729.html
- https://github.com/hongriSec/PHP-Audit-Labs/blob/master/Part2/ThinkPHP5/ThinkPHP5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E4%B9%8BSQL%E6%B3%A8%E5%85%A54.md
- https://bbs.kanxue.com/thread-271221.htm
- https://zhuanlan.zhihu.com/p/758550581
- https://cloud.tencent.com/developer/article/2598196
- https://stack.chaitin.com/vuldb/detail/505a1406-238f-4304-b6ef-f546594c36c1
- https://blog.csdn.net/weixin_53696027/article/details/130800683
- http://joker-vip.github.io/2022/03/01/ThinkPHP5%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E&&%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/Litsasuk/articles/18395417
- https://www.leavesongs.com/PENETRATION/thinkphp5-in-sqlinjection.html
- https://y4er.com/posts/thinkphp3-vuln/
- https://zhuanlan.zhihu.com/p/671206687
- https://blog.nsfocus.net/thinkphp-5-0-sql/
- https://nosec.org/m/share/1821.html
- https://nvd.nist.gov/vuln/detail/CVE-2020-20120
- https://github.com/advisories/GHSA-vcm7-88jx-3r39
- https://www.fortiguard.com/encyclopedia/ips/46928
- https://www.miggo.io/vulnerability-database/cve/CVE-2018-18530
- https://security.snyk.io/vuln/SNYK-PHP-TOPTHINKTHINKPHP-595946
- https://www.cvedetails.com/cve/CVE-2020-20120/
---

# ThinkPHP SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q5nXWq6HROXuCBmOCgBnx2BP6uiB6E7fQABuqR-vm4syuCim89KGwIVqK2Pdxk92Nw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：PHP
- **收录日期**：2021-03-15
- **PoC 状态**：Not yet public

## 描述

SQL 注入攻击指的是通过构建特殊的输入作为参数传入网站应用程序，而这些输入大都是 SQL 语法里的一些组合，通过执行 SQL 语句进而执行攻击者所要的操作，其主要原因是网站应用程序没有细致地过滤用户输入的数据，致使恶意用户可以构造非法数据侵入系统。具体来说，它是利用现有应用程序，将恶意的 SQL 语句注入到后台数据库引擎执行的能力，它可以通过在 Web 表单中输入恶意 SQL 语句得到一个存在安全漏洞的网站上的数据库，而不是按照设计者意图去执行 SQL 语句。攻击者利用 SQL 注入漏洞，可以访问或者修改数据，用来从数据库中获取，敏感信息，或者利用潜在的特征执行添加用户，导出文件等一系列恶意操作，甚至有可能获取数据库乃至系统的最高权限，利用数据库漏洞进行攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/h1ck0r/p/17826729.html
- https://github.com/hongriSec/PHP-Audit-Labs/blob/master/Part2/ThinkPHP5/ThinkPHP5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%E4%B9%8BSQL%E6%B3%A8%E5%85%A54.md
- https://bbs.kanxue.com/thread-271221.htm
- https://zhuanlan.zhihu.com/p/758550581
- https://cloud.tencent.com/developer/article/2598196
- https://stack.chaitin.com/vuldb/detail/505a1406-238f-4304-b6ef-f546594c36c1
- https://blog.csdn.net/weixin_53696027/article/details/130800683
- http://joker-vip.github.io/2022/03/01/ThinkPHP5%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E&&%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/Litsasuk/articles/18395417
- https://www.leavesongs.com/PENETRATION/thinkphp5-in-sqlinjection.html
- https://y4er.com/posts/thinkphp3-vuln/
- https://zhuanlan.zhihu.com/p/671206687
- https://blog.nsfocus.net/thinkphp-5-0-sql/
- https://nosec.org/m/share/1821.html
- https://nvd.nist.gov/vuln/detail/CVE-2020-20120
- https://github.com/advisories/GHSA-vcm7-88jx-3r39
- https://www.fortiguard.com/encyclopedia/ips/46928
- https://www.miggo.io/vulnerability-database/cve/CVE-2018-18530
- https://security.snyk.io/vuln/SNYK-PHP-TOPTHINKTHINKPHP-595946
- https://www.cvedetails.com/cve/CVE-2020-20120/
