---
title: Apache Tomcat Partial PUT远程代码执行漏洞
cve: ''
severity: 高危
type: 逻辑漏洞
vendor: apache
product: Apache Tomcat
published: '2025-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Drbe1A69aO6ZkXqV4l-pYA5rqmQBWfXXM5icoVd7ciuMfl8ohXCSgwWOMovKd71eXiDblss9pbaKglXBIboWof6IcNwsXlZSRq6eMA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Tomcat-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2025-24813.md
- https://jsut.openatom.tech/explore/journalism/detail/427334551119990784
- https://avd.aliyun.com/detail?id=AVD-2025-24813
- https://xxhc.shengda.edu.cn/info/1032/2299.htm
- https://blog.csdn.net/qq_36703700/article/details/146248931
- https://bbs.kanxue.com/thread-286023.htm
- https://www.cnblogs.com/smileleooo/p/18772389
- https://medium.com/cyberilluminati/apache-tomcat-partial-put-cve-2025-24813-rce-attempt-420786565659
- https://cloud.tencent.com/document/product/1397/116839
- https://www.gm7.org/archives/154
- https://juejin.cn/post/7634085400539414543
- https://unit42.paloaltonetworks.com/apache-cve-2025-24813-cve-2025-27636-cve-2025-29891/
- https://www.centripetal.ai/threat-research/security-bulletin-remote-code-execution-with-partial-put-on-apache-tomcat-instances
- https://nvd.nist.gov/vuln/detail/CVE-2025-24813
- https://www.herodevs.com/blog-posts/cve-2025-24813-remote-code-execution-in-apache-tomcat-via-partial-put-path-equivalence
- https://tomcat.apache.org/security-11.html
- https://lists.apache.org/thread/j5fkjv2k477os90nczf2v9l61fb0kkgq
- https://www.rapid7.com/blog/post/2025/03/19/etr-apache-tomcat-cve-2025-24813-what-you-need-to-know/
---

# Apache Tomcat Partial PUT远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Drbe1A69aO6ZkXqV4l-pYA5rqmQBWfXXM5icoVd7ciuMfl8ohXCSgwWOMovKd71eXiDblss9pbaKglXBIboWof6IcNwsXlZSRq6eMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：逻辑漏洞
- **影响产品**：Apache Tomcat
- **收录日期**：2025-03-11
- **PoC 状态**：Not yet public

## 描述

Apache Tomcat是美国阿帕奇（Apache）基金会的一款轻量级Web应用服务器。用于实现对Servlet和JavaServer Page（JSP）的支持。 Apache Tomcat 11.0.0-M1至11.0.2版本、10.1.0-M1至10.1.34版本和9.0.0.M1至9.0.98版本存在环境问题漏洞。攻击者利用该漏洞可以远程执行代码或泄露敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Tomcat-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2025-24813.md
- https://jsut.openatom.tech/explore/journalism/detail/427334551119990784
- https://avd.aliyun.com/detail?id=AVD-2025-24813
- https://xxhc.shengda.edu.cn/info/1032/2299.htm
- https://blog.csdn.net/qq_36703700/article/details/146248931
- https://bbs.kanxue.com/thread-286023.htm
- https://www.cnblogs.com/smileleooo/p/18772389
- https://medium.com/cyberilluminati/apache-tomcat-partial-put-cve-2025-24813-rce-attempt-420786565659
- https://cloud.tencent.com/document/product/1397/116839
- https://www.gm7.org/archives/154
- https://juejin.cn/post/7634085400539414543
- https://unit42.paloaltonetworks.com/apache-cve-2025-24813-cve-2025-27636-cve-2025-29891/
- https://www.centripetal.ai/threat-research/security-bulletin-remote-code-execution-with-partial-put-on-apache-tomcat-instances
- https://nvd.nist.gov/vuln/detail/CVE-2025-24813
- https://www.herodevs.com/blog-posts/cve-2025-24813-remote-code-execution-in-apache-tomcat-via-partial-put-path-equivalence
- https://tomcat.apache.org/security-11.html
- https://lists.apache.org/thread/j5fkjv2k477os90nczf2v9l61fb0kkgq
- https://www.rapid7.com/blog/post/2025/03/19/etr-apache-tomcat-cve-2025-24813-what-you-need-to-know/
