---
title: Apache Druid 远程代码执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: apache
product: Apache Druid
published: '2023-03-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PWg09CaPEHjGRpNXZ3BW7OETHYhoWB69ECQ5Ymu-_5khzhk8OtGsGv_XWgEaYIoszha2W3kLJc4irHz1PkRPtw
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/Apache%20Druid%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2021-26919%EF%BC%89.md
- https://www.anquanke.com/post/id/235831
- https://www.cnblogs.com/CoLo/p/14386264.html
- https://www.secrss.com/articles/30217
- https://stack.chaitin.com/techblog/detail/78
- https://www.modb.pro/db/377544
- https://github.com/j2ekim/CVE-2021-25646
- https://blog.nsfocus.net/apache-druid/
- https://zhuanlan.zhihu.com/p/349177662
- https://nvd.nist.gov/vuln/detail/cve-2021-25646
- https://blogs.juniper.net/en-us/threat-research/cve-2021-25646-apache-druid-embedded-javascript-remote-code-execution
- https://pentest-tools.com/vulnerabilities-exploits/apache-druid-remote-code-execution_2665
- https://www.thezdi.com/blog/2021/3/25/cve-2021-25646-getting-code-execution-on-apache-druid
- https://www.rapid7.com/db/modules/exploit/linux/http/apache_druid_js_rce/
- https://nsfocusglobal.com/apache-druid-remote-code-execution-vulnerability-notice/
---

# Apache Druid 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PWg09CaPEHjGRpNXZ3BW7OETHYhoWB69ECQ5Ymu-_5khzhk8OtGsGv_XWgEaYIoszha2W3kLJc4irHz1PkRPtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：Apache Druid
- **收录日期**：2023-03-29
- **PoC 状态**：Not yet public

## 描述

Apache Druid 前台存在远程代码执行漏洞，默认不需要授权，没有JDK版本限制，Apache Druid 全版本受到影响

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/Apache%20Druid%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2021-26919%EF%BC%89.md
- https://www.anquanke.com/post/id/235831
- https://www.cnblogs.com/CoLo/p/14386264.html
- https://www.secrss.com/articles/30217
- https://stack.chaitin.com/techblog/detail/78
- https://www.modb.pro/db/377544
- https://github.com/j2ekim/CVE-2021-25646
- https://blog.nsfocus.net/apache-druid/
- https://zhuanlan.zhihu.com/p/349177662
- https://nvd.nist.gov/vuln/detail/cve-2021-25646
- https://blogs.juniper.net/en-us/threat-research/cve-2021-25646-apache-druid-embedded-javascript-remote-code-execution
- https://pentest-tools.com/vulnerabilities-exploits/apache-druid-remote-code-execution_2665
- https://www.thezdi.com/blog/2021/3/25/cve-2021-25646-getting-code-execution-on-apache-druid
- https://www.rapid7.com/db/modules/exploit/linux/http/apache_druid_js_rce/
- https://nsfocusglobal.com/apache-druid-remote-code-execution-vulnerability-notice/
