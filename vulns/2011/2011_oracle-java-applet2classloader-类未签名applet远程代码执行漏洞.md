---
title: Oracle Java 'Applet2ClassLoader'类未签名Applet远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: oracle
product: Java
published: '2011-02-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DuEbJJIEIX93p5BVI3LkvdQcdaZY2Hsw4KViO4eKm-PUbEmicHEqVAxyeQtGYRZ27hDRWafxz7DcHOIKqAzknLEmOVP7zCGs-ZfSkbn409FJRA6fJQ_T4F33GVSU5K4SGw
references:
- https://dun.163.com/news/p/2ed957123fa841b68ec06ecb5d853112
- https://cloud.tencent.com/developer/article/2168994
- https://www.zerodayinitiative.com/advisories/zdi-11-084/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=24151
- https://www.exploit-db.com/exploits/16990
- https://fhoguin.com/2011/03/oracle-java-unsigned-applet-applet2classloader-remote-code-execution-vulnerability-zdi-11-084-explained/
- https://cve.imfht.com/analysis-public/CVE-2010-4452?lang=en
- https://slightlyrandombrokenthoughts.blogspot.com/2011/03/oracle-java-applet-clipboard-injection.html
---

# Oracle Java 'Applet2ClassLoader'类未签名Applet远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DuEbJJIEIX93p5BVI3LkvdQcdaZY2Hsw4KViO4eKm-PUbEmicHEqVAxyeQtGYRZ27hDRWafxz7DcHOIKqAzknLEmOVP7zCGs-ZfSkbn409FJRA6fJQ_T4F33GVSU5K4SGw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Java
- **收录日期**：2011-02-18
- **PoC 状态**：Not yet public

## 描述

Java运行时环境（JRE）为JAVA应用程序提供可靠的运行环境。 sun.plugin2.applet.Applet2ClassLoader类的findClass方法中存在漏洞，由于没有正确验证可疑程序提供的URL，可能会在Windows 32位和64位以及Linux 32位上以SYSTEM权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://dun.163.com/news/p/2ed957123fa841b68ec06ecb5d853112
- https://cloud.tencent.com/developer/article/2168994
- https://www.zerodayinitiative.com/advisories/zdi-11-084/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=24151
- https://www.exploit-db.com/exploits/16990
- https://fhoguin.com/2011/03/oracle-java-unsigned-applet-applet2classloader-remote-code-execution-vulnerability-zdi-11-084-explained/
- https://cve.imfht.com/analysis-public/CVE-2010-4452?lang=en
- https://slightlyrandombrokenthoughts.blogspot.com/2011/03/oracle-java-applet-clipboard-injection.html
