---
title: eFront跨站脚本漏洞和任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: eFront
published: '2012-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PqIGb1eCOjX-sZUY11IyyI8-hAvqrv1CfFsVX0GT3x7-noDwTFQFglKt3vm9xX1_VM80JM1QuFO8yvowtUuRmBk00oItqfgx6Du8
references:
- https://cve.imfht.com/detail/CVE-2012-4269
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-03584
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-26068
- https://avd.aliyun.com/product?prod=efront
- https://cve.imfht.com/detail/CVE-2014-4033
- https://nvd.nist.gov/vuln/detail/CVE-2014-4033
- https://www.exploit-db.com/exploits/30213
- https://exchange.xforce.ibmcloud.com/vulnerabilities/45574
- https://nvd.nist.gov/vuln/detail/CVE-2012-1048
- https://github.com/advisories/GHSA-8g94-jwh4-877r
---

# eFront跨站脚本漏洞和任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PqIGb1eCOjX-sZUY11IyyI8-hAvqrv1CfFsVX0GT3x7-noDwTFQFglKt3vm9xX1_VM80JM1QuFO8yvowtUuRmBk00oItqfgx6Du8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：eFront
- **收录日期**：2012-08-14
- **PoC 状态**：Not yet public

## 描述

Epignosis eFront是美国Epignosis公司的一套拥有Ajax界面的在线学习系统。该系统可通过内容编辑器、文件管理器、数字图书馆等工具来创建和管理课程。 eFront中存在跨站脚本漏洞和任意文件上传漏洞，这些漏洞源于对用户提供的输入未经正确过滤。攻击者可利用这些漏洞盗取基于cookie的认证信息，在浏览器上下文中执行任意脚本，在web服务器上下文中上传并执行任意文件，也可能导致其他的攻击。eFront 3.6.11版本中存在这些漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2012-4269
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-03584
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-26068
- https://avd.aliyun.com/product?prod=efront
- https://cve.imfht.com/detail/CVE-2014-4033
- https://nvd.nist.gov/vuln/detail/CVE-2014-4033
- https://www.exploit-db.com/exploits/30213
- https://exchange.xforce.ibmcloud.com/vulnerabilities/45574
- https://nvd.nist.gov/vuln/detail/CVE-2012-1048
- https://github.com/advisories/GHSA-8g94-jwh4-877r
