---
title: HP SiteScope 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: HPSiteScope
published: '2012-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/u5zk64vTVx5NRwBRVWWx-8k2rBUfeiWcCGSU_v4Vu7oLRvwxFgOrjC-ZoCISZ559eskD4l6QHHcbhHFpG9y-HA
references:
- https://zh-cn.tenable.com/plugins/nessus/69195
- https://avd.aliyun.com/detail?id=AVD-2012-3264
- https://www.netentsec.com/support/show-loopholeupgrade-1267.html
- https://cve.imfht.com/detail/CVE-2013-4835
- https://zone.ci/aliyun/ali_nvd/201054.html
- https://www.cnvd.org.cn/patchInfo/show/23278
- https://www.nsfocus.net/vulndb/20528
- https://seclists.org/fulldisclosure/2017/May/72
- https://www.tenable.com/plugins/nessus/69195
- https://cve.imfht.com/detail/CVE-2012-3262
- https://www.rapid7.com/db/modules/exploit/windows/http/hp_sitescope_runomagentcommand/
- https://www.zerodayinitiative.com/advisories/ZDI-12-176/
- https://www.exploit-db.com/exploits/28188
- https://support.microfocus.com/kb/kmdoc.php?id=KM02992724
- https://www.zerodayinitiative.com/advisories/ZDI-13-205/
- https://www.exploit-db.com/exploits/30473
- https://www.securityweek.com/command-injection-flaw-found-hp-sitescope/
- https://bytesdarkly.com/disclosures/2017/06/exploiting-hp-sitescope-from-zero-to-compromise.html
---

# HP SiteScope 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u5zk64vTVx5NRwBRVWWx-8k2rBUfeiWcCGSU_v4Vu7oLRvwxFgOrjC-ZoCISZ559eskD4l6QHHcbhHFpG9y-HA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：HPSiteScope
- **收录日期**：2012-09-25
- **PoC 状态**：Not yet public

## 描述

HP SiteScope是美国惠普（HP）公司的一套应用监控解决方案。该方案可在物理环境、虚拟环境和云基础设施环境中收集服务器和应用的运行状况。 HP SiteScope 11.10至11.12版本中的SOAP功能中存在未明漏洞。远程攻击者可利用该漏洞通过未知向量执行任意代码。也称ZDI-CAN-1462。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zh-cn.tenable.com/plugins/nessus/69195
- https://avd.aliyun.com/detail?id=AVD-2012-3264
- https://www.netentsec.com/support/show-loopholeupgrade-1267.html
- https://cve.imfht.com/detail/CVE-2013-4835
- https://zone.ci/aliyun/ali_nvd/201054.html
- https://www.cnvd.org.cn/patchInfo/show/23278
- https://www.nsfocus.net/vulndb/20528
- https://seclists.org/fulldisclosure/2017/May/72
- https://www.tenable.com/plugins/nessus/69195
- https://cve.imfht.com/detail/CVE-2012-3262
- https://www.rapid7.com/db/modules/exploit/windows/http/hp_sitescope_runomagentcommand/
- https://www.zerodayinitiative.com/advisories/ZDI-12-176/
- https://www.exploit-db.com/exploits/28188
- https://support.microfocus.com/kb/kmdoc.php?id=KM02992724
- https://www.zerodayinitiative.com/advisories/ZDI-13-205/
- https://www.exploit-db.com/exploits/30473
- https://www.securityweek.com/command-injection-flaw-found-hp-sitescope/
- https://bytesdarkly.com/disclosures/2017/06/exploiting-hp-sitescope-from-zero-to-compromise.html
