---
title: Restlet Framework XML Deserialization 远程代码执行漏洞
cve: ''
severity: 严重
type: 不安全的配置
vendor: ''
product: Restlet Framework
published: '2013-10-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FIPnIwDR5yTPe4bmaRVRBKpYgkbZyGAmS1LjEsdEKpy8vA2gqtV6hYJfO2sn5lbwqGzgpR_cx6NcaZdF4v1RwIqZoJVyWC_oyJ76t6-59tcnIrOS8BXnDOU
references:
- https://github.com/restlet/restlet-framework-java/issues/774
- https://community.opentext.com/cybersec/b/cybersecurity-blog/posts/remote-code-execution-and-xml-entity-expansion-injection-vulnerabilities-in-the-restlet-framework
- https://avd.aliyun.com/detail?id=AVD-2013-4221
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-4221
- https://www.pwntester.com/blog/2014/03/26/remote-code-execution-and-xml-entity-expansion-injection-vulnerabilities-in-the-restlet-framework/
- https://nvd.nist.gov/vuln/detail/CVE-2013-4221
- https://www.acunetix.com/vulnerabilities/web/restlet-framework-deserialization-of-untrusted-data-vulnerability-cve-2013-4271/
- https://security.snyk.io/vuln/SNYK-UBUNTU1810-RESTLET-273622
- https://github.com/advisories/GHSA-92j2-5r7p-6hjw
- https://cve.imfht.com/detail/CVE-2013-4221?lang=en
---

# Restlet Framework XML Deserialization 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FIPnIwDR5yTPe4bmaRVRBKpYgkbZyGAmS1LjEsdEKpy8vA2gqtV6hYJfO2sn5lbwqGzgpR_cx6NcaZdF4v1RwIqZoJVyWC_oyJ76t6-59tcnIrOS8BXnDOU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：不安全的配置
- **影响产品**：Restlet Framework
- **收录日期**：2013-10-10
- **PoC 状态**：Not yet public

## 描述

Restlet是美国Restlet公司的一个轻量级的REST框架。该框架能够将Web站点和Web服务组装到一个统一的Web应用程序中。 Restlet 2.1.4之前的版本中的ObjectRepresentation类的默认配置中存在安全漏洞，该漏洞源于程序使用Java XMLDecoder反序列化来自不可信资源的对象。远程攻击者可借助特制的XML文档利用该漏洞执行任意Java代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/restlet/restlet-framework-java/issues/774
- https://community.opentext.com/cybersec/b/cybersecurity-blog/posts/remote-code-execution-and-xml-entity-expansion-injection-vulnerabilities-in-the-restlet-framework
- https://avd.aliyun.com/detail?id=AVD-2013-4221
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-4221
- https://www.pwntester.com/blog/2014/03/26/remote-code-execution-and-xml-entity-expansion-injection-vulnerabilities-in-the-restlet-framework/
- https://nvd.nist.gov/vuln/detail/CVE-2013-4221
- https://www.acunetix.com/vulnerabilities/web/restlet-framework-deserialization-of-untrusted-data-vulnerability-cve-2013-4271/
- https://security.snyk.io/vuln/SNYK-UBUNTU1810-RESTLET-273622
- https://github.com/advisories/GHSA-92j2-5r7p-6hjw
- https://cve.imfht.com/detail/CVE-2013-4221?lang=en
