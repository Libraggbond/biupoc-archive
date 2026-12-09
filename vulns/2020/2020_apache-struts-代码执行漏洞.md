---
title: Apache Struts 代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: apache
product: Apache Struts
published: '2020-09-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pQ6ZfJImxEdTWEyNetv0Mjj81K2JUf7uti-UlUPjsJ_ZwRJl5ttvDF6Pod7lDkyRMpYBKbstuCTA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Struts-S2-066-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-50164.md
- https://www.secrss.com/articles/61552
- https://cwiki.apache.org/confluence/display/WW/S2-066
- https://nvd.nist.gov/vuln/detail/CVE-2023-50164
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://www.sonicwall.com/blog/apache-struts-path-traversal-to-rce-cve-2024-53677
- https://github.com/jakabakos/CVE-2023-50164-Apache-Struts-RCE
- https://nvd.nist.gov/vuln/detail/CVE-2024-53677
- https://cwiki.apache.org/confluence/display/WW/S2-061
- https://www.cnblogs.com/sainet/p/15632039.html
- https://zhuanlan.zhihu.com/p/672076651
- https://www.exploit-db.com/exploits/41570
- https://nvd.nist.gov/vuln/detail/CVE-2017-5638
---

# Apache Struts 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pQ6ZfJImxEdTWEyNetv0Mjj81K2JUf7uti-UlUPjsJ_ZwRJl5ttvDF6Pod7lDkyRMpYBKbstuCTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Apache Struts
- **收录日期**：2020-09-15
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）基金会的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts 2.0.0版本至2.5.20版本中存在代码执行漏洞。攻击者可借助特制的请求利用该漏洞执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Struts-S2-066-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-50164.md
- https://www.secrss.com/articles/61552
- https://cwiki.apache.org/confluence/display/WW/S2-066
- https://nvd.nist.gov/vuln/detail/CVE-2023-50164
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://www.sonicwall.com/blog/apache-struts-path-traversal-to-rce-cve-2024-53677
- https://github.com/jakabakos/CVE-2023-50164-Apache-Struts-RCE
- https://nvd.nist.gov/vuln/detail/CVE-2024-53677
- https://cwiki.apache.org/confluence/display/WW/S2-061
- https://www.cnblogs.com/sainet/p/15632039.html
- https://zhuanlan.zhihu.com/p/672076651
- https://www.exploit-db.com/exploits/41570
- https://nvd.nist.gov/vuln/detail/CVE-2017-5638
