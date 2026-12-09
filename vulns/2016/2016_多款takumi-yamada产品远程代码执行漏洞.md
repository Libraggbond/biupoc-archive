---
title: 多款Takumi Yamada产品远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Takumi Yamada
published: '2016-06-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3wgAgHh_1GRA10x1id0zj7YrF-9t1SADwkokP1gWlu3WNfkIlpFhFQaIpdxg6UFilvkTOSxBVBnxpRmz6YWxxiQWH1ru4C3WwY0iww
references:
- https://cve.imfht.com/detail/CVE-2016-4819
- https://cve.imfht.com/detail/CVE-2016-1131
- https://jvn.jp/en/jp/JVN15205734/index.html
- https://nvd.nist.gov/vuln/detail/CVE-2016-1131
- https://www.threatquarters.com/cves/CVE-2016-4819
- https://avd.aliyun.com/product?prod=dx_library
---

# 多款Takumi Yamada产品远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3wgAgHh_1GRA10x1id0zj7YrF-9t1SADwkokP1gWlu3WNfkIlpFhFQaIpdxg6UFilvkTOSxBVBnxpRmz6YWxxiQWH1ru4C3WwY0iww) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Takumi Yamada
- **收录日期**：2016-06-19
- **PoC 状态**：Not yet public

## 描述

Takumi Yamada DX Library for Borland C++、Gnu C++和Visual C++都是日本Takumi Yamada公司的开源的基于Borland C++、Gnu C++和Visual C++用于创建Windows应用程序的库。 多款Takumi Yamada产品的printfDx函数中存在安全漏洞。远程攻击者可借助特制的字符串利用该漏洞执行任意代码。以下产品及版本受到影响：Takumi Yamada DX Library for Borland C++ 3.13f版本至3.16b版本，DX Library for Gnu C++ 3.13f版本至3.16b版本，DX Library for Visual C++ 3.13f版本至3.16b版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2016-4819
- https://cve.imfht.com/detail/CVE-2016-1131
- https://jvn.jp/en/jp/JVN15205734/index.html
- https://nvd.nist.gov/vuln/detail/CVE-2016-1131
- https://www.threatquarters.com/cves/CVE-2016-4819
- https://avd.aliyun.com/product?prod=dx_library
