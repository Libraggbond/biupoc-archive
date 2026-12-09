---
title: HP Business Service Management远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP Business Service Management
published: '2012-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uk2Tm-HEMdRf8mht6Ov7_a7WijlTHE_OXD7meJucIrmQLkFUqOhQRmzLzbPFVVUW5QwbyaEg6pbu7DR3x_ARgvG3iWTjqYirD84IVmpalCJn
references:
- https://www.kb.cert.org/vuls/id/859230
- https://nvd.nist.gov/vuln/detail/CVE-2016-4405
- https://support.microfocus.com/kb/kmdoc.php?id=KM02994108
- https://cve.circl.lu/search?vendor=Hewlett+Packard+Enterprise&product=HP+Business+Service+Manager
- https://community.opentext.com/it_ops_mgt/ops-bdg/f/discussions/11704/bsm-9-12-security-vulnerability
- https://www1.szu.edu.cn/nc/view.asp?id=504
- https://security.zone.ci/aliyun/ali_nvd/199107.html
- https://uceka.com/2016/10/25/hpe-business-service-management-bsm-reflected-xss-cve-2016-4392/
- https://support.hpe.com/hpsc/doc/public/display?docLocale=en_US&docId=emr_na-c05316329
---

# HP Business Service Management远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uk2Tm-HEMdRf8mht6Ov7_a7WijlTHE_OXD7meJucIrmQLkFUqOhQRmzLzbPFVVUW5QwbyaEg6pbu7DR3x_ARgvG3iWTjqYirD84IVmpalCJn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP Business Service Management
- **收录日期**：2012-05-22
- **PoC 状态**：Not yet public

## 描述

HPE Business Service Management（BSM）是美国惠普企业（Hewlett Packard Enterprise，HPE）公司的一套集成了网络、服务器、应用程序和业务事务监控的端到端管理解决方案。 HP Business Service Management中存在远程代码执行漏洞。远程攻击者可利用该漏洞以系统级权限执行任意代码，导致完全操控受影响计算机。HP Business Service Management 9.12版本中存在该漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.kb.cert.org/vuls/id/859230
- https://nvd.nist.gov/vuln/detail/CVE-2016-4405
- https://support.microfocus.com/kb/kmdoc.php?id=KM02994108
- https://cve.circl.lu/search?vendor=Hewlett+Packard+Enterprise&product=HP+Business+Service+Manager
- https://community.opentext.com/it_ops_mgt/ops-bdg/f/discussions/11704/bsm-9-12-security-vulnerability
- https://www1.szu.edu.cn/nc/view.asp?id=504
- https://security.zone.ci/aliyun/ali_nvd/199107.html
- https://uceka.com/2016/10/25/hpe-business-service-management-bsm-reflected-xss-cve-2016-4392/
- https://support.hpe.com/hpsc/doc/public/display?docLocale=en_US&docId=emr_na-c05316329
