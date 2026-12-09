---
title: Red Hat JBoss Enterprise Application Platform 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Red Hat
published: '2014-01-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MVkSmQG89mSdxwv4raa4RIF0-uhhiCMSr2jLB4h49hud8Qvz22Ssp6A7QuCEdi_4CtTvsXV3NewAZcElzYXWWaT0eaP0PhUE1ZVlcOrPJ81G_F6WieiA7NKB5lZHGzYVRg
references:
- https://cve.imfht.com/detail/CVE-2013-2185
- https://avd.aliyun.com/detail?id=AVD-2013-2185
- https://www.oscs1024.com/hd/MPS-2014-0348
- https://security.snyk.io/vuln/SNYK-JAVA-ORGJBOSSWEB-30124
- https://www.acunetix.com/vulnerabilities/web/jboss-eap-unrestricted-upload-of-file-with-dangerous-type-vulnerability-cve-2017-12617/
- https://access.redhat.com/security/cve/cve-2020-1745
- https://access.redhat.com/security/cve/cve-2020-1938
- https://www.miggo.io/vulnerability-database/cve/CVE-2013-2185
- https://www.cnblogs.com/arrest/articles/17509983.html
- https://kradress.github.io/2022/03/28/%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%BC%8F%E6%B4%9E%E4%B9%8Bjboss.html
---

# Red Hat JBoss Enterprise Application Platform 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MVkSmQG89mSdxwv4raa4RIF0-uhhiCMSr2jLB4h49hud8Qvz22Ssp6A7QuCEdi_4CtTvsXV3NewAZcElzYXWWaT0eaP0PhUE1ZVlcOrPJ81G_F6WieiA7NKB5lZHGzYVRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Red Hat
- **收录日期**：2014-01-20
- **PoC 状态**：Not yet public

## 描述

Red Hat JBoss Enterprise Application Platform（EAP）是美国红帽（Red Hat）公司的一套开源、基于J2EE的中间件平台。该平台主要用于构建、部署和托管Java应用程序与服务。 Red Hat JBoss EAP中存在任意文件上传漏洞，该漏洞源于程序没有充分过滤用户提交的输入。攻击者可利用该漏洞上传任意文件到受影响计算机，可导致在应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2013-2185
- https://avd.aliyun.com/detail?id=AVD-2013-2185
- https://www.oscs1024.com/hd/MPS-2014-0348
- https://security.snyk.io/vuln/SNYK-JAVA-ORGJBOSSWEB-30124
- https://www.acunetix.com/vulnerabilities/web/jboss-eap-unrestricted-upload-of-file-with-dangerous-type-vulnerability-cve-2017-12617/
- https://access.redhat.com/security/cve/cve-2020-1745
- https://access.redhat.com/security/cve/cve-2020-1938
- https://www.miggo.io/vulnerability-database/cve/CVE-2013-2185
- https://www.cnblogs.com/arrest/articles/17509983.html
- https://kradress.github.io/2022/03/28/%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%BC%8F%E6%B4%9E%E4%B9%8Bjboss.html
