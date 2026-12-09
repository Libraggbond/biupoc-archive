---
title: Maarch Letterbox 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Maarch Letterbox
published: '2015-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4VE5lJPEUdFclU0667uj-rn2xeRhkBpvwwUHrvCEynpKm_pzvmpsyOMWQHAoopacUacdm8pR616FK_3ec_0xL28Oes4
references:
- https://avd.aliyun.com/detail?id=AVD-2015-1587
- https://www.exploit-db.com/exploits/35113
- https://cxsecurity.com/cveproduct/26639/letterbox/
- https://www.threatquarters.com/cves/CVE-2015-1587
- https://cve.imfht.com/analysis-public/CVE-2015-1587?lang=en
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-07767
- https://www.ruijie.com.cn/cp/xw-cp-aq-ipswxbk/40165
- https://ganmax.com/webapps-maarch-letterbox-2-8-insecure-cookies-login-bypass/
---

# Maarch Letterbox 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4VE5lJPEUdFclU0667uj-rn2xeRhkBpvwwUHrvCEynpKm_pzvmpsyOMWQHAoopacUacdm8pR616FK_3ec_0xL28Oes4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Maarch Letterbox
- **收录日期**：2015-02-19
- **PoC 状态**：Not yet public

## 描述

Maarch Letterbox是法国Maarch公司的一套文档管理系统。该系统提供记录管理、收发管理和权限管理等功能。 Maarch Letterbox 2.8及之前版本和GEC/GED 1.4及之前版本的file_to_index.php脚本中存在任意文件上传漏洞。远程攻击者可通过上传带有PHP扩展的文件，并发送直接的请求访问该文件利用该漏洞执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2015-1587
- https://www.exploit-db.com/exploits/35113
- https://cxsecurity.com/cveproduct/26639/letterbox/
- https://www.threatquarters.com/cves/CVE-2015-1587
- https://cve.imfht.com/analysis-public/CVE-2015-1587?lang=en
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-07767
- https://www.ruijie.com.cn/cp/xw-cp-aq-ipswxbk/40165
- https://ganmax.com/webapps-maarch-letterbox-2-8-insecure-cookies-login-bypass/
