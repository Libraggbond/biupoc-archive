---
title: UUSee UUPlayer ActiveX控件'SendLogAction()'方法远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: UUSee UUPlayer
published: '2011-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fJOXwksF385i2NG6LxKKTtgWBEth4bCTbb6ksi-zw-n-8ArNg73MPntNqFn5q9KUE9HN4sBYA0ZuzMafEcgLxPuXIlxl1aIxfTwl2OExAlo4RJOxBTmKeE5Fhws_HtC8a7_5lA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-2589
- https://cve.imfht.com/detail/CVE-2011-2589
- https://www.nsfocus.net/vulndb/17418
- https://cve.imfht.com/detail/CVE-2011-2589?lang=en
- https://www.cisa.gov/news-events/bulletins/sb11-228
- https://www.vicarius.io/vsociety/vulnerabilities/cve-2011-2589
- https://cve.yack.one/products/uusee:uuplayer-activex-control
- https://cxsecurity.com/cveproduct/9360/15252/uusee/
---

# UUSee UUPlayer ActiveX控件'SendLogAction()'方法远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fJOXwksF385i2NG6LxKKTtgWBEth4bCTbb6ksi-zw-n-8ArNg73MPntNqFn5q9KUE9HN4sBYA0ZuzMafEcgLxPuXIlxl1aIxfTwl2OExAlo4RJOxBTmKeE5Fhws_HtC8a7_5lA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：UUSee UUPlayer
- **收录日期**：2011-08-10
- **PoC 状态**：Not yet public

## 描述

UUSee网络电视是悠视网打造的一款全新网络电视收看软件。 UUSee在UUPlayer ActiveX控件的实现上存在远程代码执行漏洞。在处理"SendLogAction()"方法时，UUPlayer ActiveX控件中存在边界错误，可通过超长的参数造成对缓冲区溢出，远程攻击者可利用此漏洞在使用ActiveX控件的应用程序中执行任意代码，可能造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-2589
- https://cve.imfht.com/detail/CVE-2011-2589
- https://www.nsfocus.net/vulndb/17418
- https://cve.imfht.com/detail/CVE-2011-2589?lang=en
- https://www.cisa.gov/news-events/bulletins/sb11-228
- https://www.vicarius.io/vsociety/vulnerabilities/cve-2011-2589
- https://cve.yack.one/products/uusee:uuplayer-activex-control
- https://cxsecurity.com/cveproduct/9360/15252/uusee/
