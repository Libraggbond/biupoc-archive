---
title: WebCards '添加图像宏指令'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: WebCards
published: '2008-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PaC5gvBxszdk6Sjdd7pbQk45X2gx5tFx6muGlu7SujTvG6YmRmmbxfsMchrbIdF1AEOVDL_e_5SCmZWP-0Ng05SaAVPJ0yMJIZnYXIVehmDeoCw
references:
- https://cve.imfht.com/detail/CVE-2008-4878?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2008-4878
- https://www.cve.org/CVERecord?id=CVE-2008-4878
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46222
- https://www.exploit-db.com/exploits/6869
- https://cve.imfht.com/detail/CVE-2008-4878
- http://securityreason.com/securityalert/4535
- http://secunia.com/advisories/32440
---

# WebCards '添加图像宏指令'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PaC5gvBxszdk6Sjdd7pbQk45X2gx5tFx6muGlu7SujTvG6YmRmmbxfsMchrbIdF1AEOVDL_e_5SCmZWP-0Ng05SaAVPJ0yMJIZnYXIVehmDeoCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WebCards
- **收录日期**：2008-11-01
- **PoC 状态**：Not yet public

## 描述

WebCards是一个功能强大易于使用的网站电子卡系统。 WebCards 1.3版本中的"添加图像宏指令" 存在未限制文件上传漏洞。远程认证管理员可以通过先上传一个带有可执行性扩展名的文件，然后再借助对该文件的一个直接请求来访问它，从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2008-4878?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2008-4878
- https://www.cve.org/CVERecord?id=CVE-2008-4878
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46222
- https://www.exploit-db.com/exploits/6869
- https://cve.imfht.com/detail/CVE-2008-4878
- http://securityreason.com/securityalert/4535
- http://secunia.com/advisories/32440
