---
title: HPE IMC 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HPE IMC
published: '2016-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s30Zm6nZXmI7zCcgP-oPcm8rf0bHn4A_wQhFwcpp0nBRu7c6R6LPhW0-NbYmOF1Hk-9vnnQMOA80Ml4
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-21601
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-58758
- https://www.tenablecloud.cn/plugins/nessus/100868
- https://m.10100.com/article/29833212
- https://www.exploit-db.com/exploits/44648
- https://zhiliao.h3c.com/questions/dispcont/255262
- https://cloud.tencent.com/developer/article/2395783
- https://github.com/Sec-Fork/POC-20250106/blob/main/H3C/H3C-iMC%E6%99%BA%E8%83%BD%E7%AE%A1%E7%90%86%E4%B8%AD%E5%BF%83%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-4567).md
- https://blog.csdn.net/weixin_44337800/article/details/141228364
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-21591
- https://avd.aliyun.com/detail?id=AVD-2020-7154
- https://www.exploit-db.com/exploits/43493
- https://zone.ci/aliyun/ali_nvd/184062.html
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbhf03745en_us
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw04036en_us
- https://www.tenable.com/blog/tenable-research-advisory-multiple-hpe-imc-vulnerabilities-could-lead-to-remote-code-execution
- https://www.rapid7.com/db/modules/exploit/windows/misc/hp_imc_dbman_restartdb_unauth_rce/
- https://github.com/advisories/GHSA-gpv3-f535-563w
- https://cloud.tencent.com/developer/article/1070459
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-16942
---

# HPE IMC 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s30Zm6nZXmI7zCcgP-oPcm8rf0bHn4A_wQhFwcpp0nBRu7c6R6LPhW0-NbYmOF1Hk-9vnnQMOA80Ml4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HPE IMC
- **收录日期**：2016-07-16
- **PoC 状态**：Not yet public

## 描述

HPE IMC是美国惠普企业（Hewlett Packard Enterprise，HPE）公司的一套企业软件网络管理工具。Apache Commons Collections（ACC）是美国阿帕奇（Apache）软件基金会的一个Apache Commons项目的Commons Proper（可重复利用Java组件库）中的组件，它可以扩展或增加Java集合框架。 HPE iMC PLAT和其他网络产品中使用的ACC中存在远程代码执行漏洞。攻击者可利用该漏洞在受影响应用程序上下文中执行任意代码。以下产品受到影响HPE iMC PLAT 7.2 E0403P04之前的版本，HPE IMC EAD 7.2 E0405P05之前的版本，HPE IMC APM 7.2 E0401P04之前的版本，HPE IMC NTA 7.2 E0401P01之前的版本，HPE IMC BIMS 7.2 E0402P02之前的版本，HPE IMC UAM_TAM 7.2 E0405P05之前的版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2017-21601
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-58758
- https://www.tenablecloud.cn/plugins/nessus/100868
- https://m.10100.com/article/29833212
- https://www.exploit-db.com/exploits/44648
- https://zhiliao.h3c.com/questions/dispcont/255262
- https://cloud.tencent.com/developer/article/2395783
- https://github.com/Sec-Fork/POC-20250106/blob/main/H3C/H3C-iMC%E6%99%BA%E8%83%BD%E7%AE%A1%E7%90%86%E4%B8%AD%E5%BF%83%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-4567).md
- https://blog.csdn.net/weixin_44337800/article/details/141228364
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-21591
- https://avd.aliyun.com/detail?id=AVD-2020-7154
- https://www.exploit-db.com/exploits/43493
- https://zone.ci/aliyun/ali_nvd/184062.html
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbhf03745en_us
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw04036en_us
- https://www.tenable.com/blog/tenable-research-advisory-multiple-hpe-imc-vulnerabilities-could-lead-to-remote-code-execution
- https://www.rapid7.com/db/modules/exploit/windows/misc/hp_imc_dbman_restartdb_unauth_rce/
- https://github.com/advisories/GHSA-gpv3-f535-563w
- https://cloud.tencent.com/developer/article/1070459
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-16942
