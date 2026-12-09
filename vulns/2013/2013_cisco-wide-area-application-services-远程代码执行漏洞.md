---
title: Cisco Wide Area Application Services 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: cisco
product: Cisco Wide Area Application Services
published: '2013-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JQaz6DD2TVkQ7F3h3vB-uWHjDEVPdKsNPko64bK9re6F6L7QFtv1ivjmdF-Ee8Ob1668l8MBWjCulzygoyzh783CxVAhLkEBJwwJDeS8IQDNplkbFh59cw
references:
- https://zone.ci/aliyun/ali_nvd/194540.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20140521-waas.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20131106-waasm
- https://www.cisco.com/c/en/us/support/routers/wide-area-application-services-waas-software/products-security-advisories-list.tab2.html
- https://seclists.org/fulldisclosure/2013/Jul/273
- https://www.zerodayinitiative.com/advisories/ZDI-13-276/
---

# Cisco Wide Area Application Services 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JQaz6DD2TVkQ7F3h3vB-uWHjDEVPdKsNPko64bK9re6F6L7QFtv1ivjmdF-Ee8Ob1668l8MBWjCulzygoyzh783CxVAhLkEBJwwJDeS8IQDNplkbFh59cw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Cisco Wide Area Application Services
- **收录日期**：2013-08-01
- **PoC 状态**：Not yet public

## 描述

Cisco Wide Area Application Services（WAAS）是美国思科（Cisco）公司的一套广域网链路加速软件。该软件主要用于带宽小和延时大的链路环境。 Central Manager (CM)配置中的Cisco WAAS Software中的Web服务中存在安全漏洞，该漏洞源于程序没有充分验证输入。远程攻击者可通过特制的POST请求到受影响系统，利用该漏洞执行任意代码。Cisco WAAS Software 4.x，Cisco WAAS Software 5.0.3e之前的5.x版本，Cisco WAAS Software 5.1.1c之前的5.1.x版本，Cisco WAAS Software 5.2.1之前的5.2.x版本受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/194540.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20140521-waas.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20131106-waasm
- https://www.cisco.com/c/en/us/support/routers/wide-area-application-services-waas-software/products-security-advisories-list.tab2.html
- https://seclists.org/fulldisclosure/2013/Jul/273
- https://www.zerodayinitiative.com/advisories/ZDI-13-276/
