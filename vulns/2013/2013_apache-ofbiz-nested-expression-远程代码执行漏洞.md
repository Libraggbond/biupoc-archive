---
title: Apache OFBiz Nested Expression 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: apache
product: Apache OFBiz
published: '2013-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yPWqA5JzCvHPvgAYwGOq8s3FegOvmmAa5kPtIqmvAz13WblGJ5OxJufBcXgXX44zSdSgs_Z-20e0M0WTCT-ZFKLtzA9O_la7F8RK5Pf2uZk09A
references:
- https://www.tenable.com/plugins/nessus/69100
- https://seclists.org/fulldisclosure/2013/Jul/191
- https://cxsecurity.com/issue/WLB-2013070159
- https://cve.imfht.com/detail/CVE-2013-2250?lang=en
- https://vulners.com/seebug/SSV:60974
- https://nki.gov.hu/figyelmeztetesek/serulekenysegek/apache-ofbiz-cross-site-scripting-es-beagyazott-kifejezes-kiertekelesi-serulekenysegek/
---

# Apache OFBiz Nested Expression 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yPWqA5JzCvHPvgAYwGOq8s3FegOvmmAa5kPtIqmvAz13WblGJ5OxJufBcXgXX44zSdSgs_Z-20e0M0WTCT-ZFKLtzA9O_la7F8RK5Pf2uZk09A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Apache OFBiz
- **收录日期**：2013-08-16
- **PoC 状态**：Not yet public

## 描述

Apache Open For Business Project（也称OFBiz）是美国阿帕奇（Apache）软件基金会的一套企业资源计划（ERP）系统。该系统提供了一整套基于Java的Web应用程序组件和工具。 Apache OFBiz中存在安全漏洞，该漏洞源于程序处理嵌套表达式存在错误。远程攻击者可通过参数中的JUEL元字符，利用该漏洞执行任意的Unified Expression Language (UEL)函数。以下版本受到影响：Apache OFBiz 10.04.01至10.04.05版本，11.04.01至11.04.02版本及12.04.01版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/plugins/nessus/69100
- https://seclists.org/fulldisclosure/2013/Jul/191
- https://cxsecurity.com/issue/WLB-2013070159
- https://cve.imfht.com/detail/CVE-2013-2250?lang=en
- https://vulners.com/seebug/SSV:60974
- https://nki.gov.hu/figyelmeztetesek/serulekenysegek/apache-ofbiz-cross-site-scripting-es-beagyazott-kifejezes-kiertekelesi-serulekenysegek/
