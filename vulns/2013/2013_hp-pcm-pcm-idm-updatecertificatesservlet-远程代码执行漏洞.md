---
title: HP PCM/PCM+/IDM ‘UpdateCertificatesServlet’远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HPPCM
published: '2013-09-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b18LyGzS-jFQ_eUUqUpDo35ztULnbfxJJC5rh-ZihPtBGth2LJd3jfpCJxd1KOLJr_hFiwEDWYWJTjn8CCIrrROfM2uNC_HXodWnpMJosI5GAbPgCN3nAfpu7c_F-ak
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-4812
- https://www.nsfocus.net/vulndb/24729
- https://avd.aliyun.com/detail?id=AVD-2013-4812
- https://www.exploit-db.com/exploits/28337
- https://www.rapid7.com/db/modules/exploit/windows/http/hp_pcm_snac_update_certificates/
- https://www.zerodayinitiative.com/advisories/zdi-13-225/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=27336
- https://advisories.checkpoint.com/defense/advisories/public/2013/cpai-29-sep3.html/
- http://h20565.www2.hp.com/portal/site/hpsc/template.PAGE/public/kb/docDisplay/?docId=emr_na-c03897409
- https://isc.sans.edu/data/port.html
---

# HP PCM/PCM+/IDM ‘UpdateCertificatesServlet’远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b18LyGzS-jFQ_eUUqUpDo35ztULnbfxJJC5rh-ZihPtBGth2LJd3jfpCJxd1KOLJr_hFiwEDWYWJTjn8CCIrrROfM2uNC_HXodWnpMJosI5GAbPgCN3nAfpu7c_F-ak) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HPPCM
- **收录日期**：2013-09-16
- **PoC 状态**：Not yet public

## 描述

HP ProCurve Manager Plus（又名PCM+）是美国惠普（HP）公司的一套基于Windows的网络管理平台。HP Identity Driven Manager（IDM）是其中的一个可对网络安全和性能进行配置的插件。 HP PCM，HP PCM+，HP IDM中的SNAC注册服务器中的UpdateCertificatesServlet应用程序中存在远程代码执行漏洞，该漏洞源于程序没有正确过滤‘fileName’参数。远程攻击者可利用该漏洞上传.jsp格式的文件，可执行任意代码。以下版本受到影响：HP PCM 3.20和4.0版本，PCM+ 3.20和4.0版本，IDM 4.0版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-4812
- https://www.nsfocus.net/vulndb/24729
- https://avd.aliyun.com/detail?id=AVD-2013-4812
- https://www.exploit-db.com/exploits/28337
- https://www.rapid7.com/db/modules/exploit/windows/http/hp_pcm_snac_update_certificates/
- https://www.zerodayinitiative.com/advisories/zdi-13-225/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=27336
- https://advisories.checkpoint.com/defense/advisories/public/2013/cpai-29-sep3.html/
- http://h20565.www2.hp.com/portal/site/hpsc/template.PAGE/public/kb/docDisplay/?docId=emr_na-c03897409
- https://isc.sans.edu/data/port.html
