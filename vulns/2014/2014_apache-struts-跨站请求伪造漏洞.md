---
title: Apache Struts 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: apache
product: Apache Struts
published: '2014-12-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BAUynyvVzhuAmtmPIj1GoJ8bsvW5IJ5-_BmYvSF97WYCovqfHHhs6CcafHZp7ZkwVL5c9IiDTfrNxIhsYIP_kxY
references:
- https://www.linuxidc.com/Linux/2016-07/132936.htm
- https://github.com/advisories/GHSA-38qw-j787-v8c2
- https://advisories.gitlab.com/maven/org.apache.struts/struts-master/CVE-2016-4430/
- https://cve.imfht.com/detail/CVE-2016-2162
- https://www.hkcert.org/tc/security-bulletin/apache-structs-multiple-vulnerabilities-2
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=560
- https://avd.aliyun.com/detail?id=AVD-2012-4386
- https://www.oscs1024.com/hd/MPS-2012-3426
- https://struts.apache.org/security/
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHESTRUTS-30057
---

# Apache Struts 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BAUynyvVzhuAmtmPIj1GoJ8bsvW5IJ5-_BmYvSF97WYCovqfHHhs6CcafHZp7ZkwVL5c9IiDTfrNxIhsYIP_kxY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Apache Struts
- **收录日期**：2014-12-10
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts 2.0.0版本至2.3.16.3版本中存在跨站请求伪造漏洞，该漏洞源于程序使用可预测的值。远程攻击者可利用该漏洞绕过CSRF保护机制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.linuxidc.com/Linux/2016-07/132936.htm
- https://github.com/advisories/GHSA-38qw-j787-v8c2
- https://advisories.gitlab.com/maven/org.apache.struts/struts-master/CVE-2016-4430/
- https://cve.imfht.com/detail/CVE-2016-2162
- https://www.hkcert.org/tc/security-bulletin/apache-structs-multiple-vulnerabilities-2
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=560
- https://avd.aliyun.com/detail?id=AVD-2012-4386
- https://www.oscs1024.com/hd/MPS-2012-3426
- https://struts.apache.org/security/
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHESTRUTS-30057
