---
title: C-BOARD Moyuku 任意文件上传漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: C-BOARD
published: '2015-04-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yzJz224VFWge_iVk70KsOgJolo5h_Z4L7RGeYJyxk_BrdMANxatZQ68M8BPODVZ4Z0kvb9mYrGnpYcDO4STPAFXu
references:
- https://cve.imfht.com/detail/CVE-2015-0877
- https://cve.imfht.com/detail/CVE-2015-0877?lang=en
- https://www.cve.org/CVERecord?id=CVE-2015-0877
- http://opencve.cisoteria.com/cve?vendor=c-board_moyuku_project
- https://github.com/advisories/GHSA-hgxg-8qx8-qpcr
- https://jvn.jp/en/jp/JVN73261710/index.html
- https://www.threatquarters.com/cves/CVE-2015-0877
- https://strobes.co/vi/cve/CVE-2015-0877
---

# C-BOARD Moyuku 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yzJz224VFWge_iVk70KsOgJolo5h_Z4L7RGeYJyxk_BrdMANxatZQ68M8BPODVZ4Z0kvb9mYrGnpYcDO4STPAFXu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：C-BOARD
- **收录日期**：2015-04-06
- **PoC 状态**：Not yet public

## 描述

C-BOARD Moyuku是一套免费的基于Perl语言的Web留言版系统。 C-BOARD Moyuku 1.03 b2及之前版本的app/lib/mlf.pl文件中存在任意文件上传漏洞。远程攻击者可通过上传名称中带有‘\0’字符的文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2015-0877
- https://cve.imfht.com/detail/CVE-2015-0877?lang=en
- https://www.cve.org/CVERecord?id=CVE-2015-0877
- http://opencve.cisoteria.com/cve?vendor=c-board_moyuku_project
- https://github.com/advisories/GHSA-hgxg-8qx8-qpcr
- https://jvn.jp/en/jp/JVN73261710/index.html
- https://www.threatquarters.com/cves/CVE-2015-0877
- https://strobes.co/vi/cve/CVE-2015-0877
