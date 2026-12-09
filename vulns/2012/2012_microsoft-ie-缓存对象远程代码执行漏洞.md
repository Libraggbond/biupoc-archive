---
title: Microsoft IE 缓存对象远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft IE
published: '2012-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LpsiqJ-hbLjvZETrVs1msF-hKoWu2CLS_X4Wa-Lq21jIBgL5FolMUzwVEfnH4YJeEW1ztbK3v1Y1e48d4RnC7XpYXOf1-YJYpix9Og
references:
- https://cve.imfht.com/detail/CVE-2012-1522
- http://www.linuxidc.com/Linux/2012-07/65080.htm
- https://www.nsfocus.net/vulndb/19963
- http://cve.scap.org.cn/vulnerability/VHN-53312
- https://www.secrss.com/articles/13961
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-1367
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-093
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
---

# Microsoft IE 缓存对象远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LpsiqJ-hbLjvZETrVs1msF-hKoWu2CLS_X4Wa-Lq21jIBgL5FolMUzwVEfnH4YJeEW1ztbK3v1Y1e48d4RnC7XpYXOf1-YJYpix9Og) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft IE
- **收录日期**：2012-07-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer（IE）是美国微软（Microsoft）公司开发的一款Web浏览器，是Windows操作系统附带的默认浏览器。 Microsoft IE 9浏览器中存在漏洞，该漏洞源于未正确处理内存中的对象。远程攻击者可利用该漏洞通过访问删除的对象执行任意代码。又名‘缓存对象远程代码执行漏洞’。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2012-1522
- http://www.linuxidc.com/Linux/2012-07/65080.htm
- https://www.nsfocus.net/vulndb/19963
- http://cve.scap.org.cn/vulnerability/VHN-53312
- https://www.secrss.com/articles/13961
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-1367
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-093
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
