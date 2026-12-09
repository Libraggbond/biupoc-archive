---
title: Panasonic Network Camera Recorder 远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Panasonic Network Camera
published: '2014-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BdVYrGTVE0WFEkalivd-BgxboM4c71DrdFp88q8r9G3lMbkc3sg9nlTOULUPLBwHJ2u0rbXv-8nEo3vzFsT_8CIwntbzh0_MmueArtxibln_v1bEEA
references:
- https://www.zerodayinitiative.com/advisories/ZDI-14-363/
- https://nvd.nist.gov/vuln/detail/CVE-2014-8756
- https://cve.imfht.com/detail/CVE-2014-8756
- https://avd.aliyun.com/detail?id=AVD-2014-8756
- https://github.com/advisories/GHSA-9jw3-v2q3-cr66
- https://app.opencve.io/cve/CVE-2014-8756
- https://www.cctvcalculator.net/en/knowledges/vulnerability-database/
---

# Panasonic Network Camera Recorder 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BdVYrGTVE0WFEkalivd-BgxboM4c71DrdFp88q8r9G3lMbkc3sg9nlTOULUPLBwHJ2u0rbXv-8nEo3vzFsT_8CIwntbzh0_MmueArtxibln_v1bEEA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Panasonic Network Camera
- **收录日期**：2014-10-17
- **PoC 状态**：Not yet public

## 描述

Panasonic Network Camera Recorder是日本松下电器（Panasonic）公司的一款网络摄像机记录仪。 Panasonic Network Camera Recorder 4.04R03之前版本的NcrCtl4.NcrNet.1控件中存在安全漏洞，该漏洞源于用户可以通过GetVOLHeader方法向任意地址写入空字节。远程攻击者可利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-14-363/
- https://nvd.nist.gov/vuln/detail/CVE-2014-8756
- https://cve.imfht.com/detail/CVE-2014-8756
- https://avd.aliyun.com/detail?id=AVD-2014-8756
- https://github.com/advisories/GHSA-9jw3-v2q3-cr66
- https://app.opencve.io/cve/CVE-2014-8756
- https://www.cctvcalculator.net/en/knowledges/vulnerability-database/
