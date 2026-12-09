---
title: OpenSNS 开源社交系统 ChinaCityController.class.php 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: OpenSNS
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SzOOAdKnoKuxkGV6-41J5Of_VWg2MkWzCK_ijdquRm0SKRcr9S-k87Mcwwgc-sXMYvypH6Sy2F0gd6i_H-QH0_AgPmg4ih24gvIsuYDPPoJX4lQs2IIV7Fw4I5IXU_WT2TLgSCSLStaB
references:
- https://www.ddpoc.com/DVB-2025-8778.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-101547
- https://nvd.nist.gov/vuln/detail/CVE-2020-21725
- https://nvd.nist.gov/vuln/detail/CVE-2020-21726
- https://github.com/Apibug/SecPost/blob/main/OpenSNS%20v6.1.0%20%E5%89%8D%E5%8F%B0sql%E6%B3%A8%E5%85%A5.md
- https://avd.aliyun.com/detail?id=AVD-2020-21726
- https://peiqi.wgpsec.org/wiki/cms/OpenSNS/OpenSNS%20ChinaCityController.class.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
---

# OpenSNS 开源社交系统 ChinaCityController.class.php 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SzOOAdKnoKuxkGV6-41J5Of_VWg2MkWzCK_ijdquRm0SKRcr9S-k87Mcwwgc-sXMYvypH6Sy2F0gd6i_H-QH0_AgPmg4ih24gvIsuYDPPoJX4lQs2IIV7Fw4I5IXU_WT2TLgSCSLStaB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：OpenSNS
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

OpenSNS是想天科技开发的一款综合性社交软件，可以快速搭建类似于新浪微博的社交网站，支持PC端、微信端和APP端访问。OpenSNSChinaCityController.class.php 存在SQL注入漏洞，攻击者可以通过该漏洞获取服务器铭感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8778.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-101547
- https://nvd.nist.gov/vuln/detail/CVE-2020-21725
- https://nvd.nist.gov/vuln/detail/CVE-2020-21726
- https://github.com/Apibug/SecPost/blob/main/OpenSNS%20v6.1.0%20%E5%89%8D%E5%8F%B0sql%E6%B3%A8%E5%85%A5.md
- https://avd.aliyun.com/detail?id=AVD-2020-21726
- https://peiqi.wgpsec.org/wiki/cms/OpenSNS/OpenSNS%20ChinaCityController.class.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
