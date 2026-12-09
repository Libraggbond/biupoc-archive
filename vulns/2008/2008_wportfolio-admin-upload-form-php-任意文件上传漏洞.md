---
title: wPortfolio '/admin/upload_form.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: wPortfolio
published: '2008-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Csk7tdo8RYXAy1JuZ11JQOWCmiP1kjD69n2JKxaTZoIMXhecIc4Aw3YhI8_iZZb1yjzVq1LrALo-JxSqUjh9mCW4jp9g3CmO8NbP5hb8FXKBLLA-_0_Z
references:
- https://github.com/gosirys/Exploits/blob/main/wPortfolio%200.3%20-%20Arbitrary%20File%20Upload.pl
- https://vfocus.net/art/20081120/4138.html
- https://scaprepo.com/relation.jsp?relationId=CVE-2008-5220&search=CVE-2008-5220&filter=
- https://www.threatquarters.com/cves/CVE-2008-5220
- https://www.wafai.cn/vulnerabilities/CVE-2008-5220
- https://cve.komodosec.com/cve-list.php?search=quest&year=&has_exploit=&results_per_page=15&sort=cvss_score2&order=ascending&page_number=2386
---

# wPortfolio '/admin/upload_form.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Csk7tdo8RYXAy1JuZ11JQOWCmiP1kjD69n2JKxaTZoIMXhecIc4Aw3YhI8_iZZb1yjzVq1LrALo-JxSqUjh9mCW4jp9g3CmO8NbP5hb8FXKBLLA-_0_Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：wPortfolio
- **收录日期**：2008-11-26
- **PoC 状态**：Not yet public

## 描述

wPortfolio是一个基于PHP和Mysql的发布图片库的内容管理系统。wPortfolio 0.3 及其早期版本的admin/upload_form.php中存在无限制文件上传漏洞。远程攻击者可以借助上传一个具有可执行扩展名的文件并在admin/tmp/中的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/gosirys/Exploits/blob/main/wPortfolio%200.3%20-%20Arbitrary%20File%20Upload.pl
- https://vfocus.net/art/20081120/4138.html
- https://scaprepo.com/relation.jsp?relationId=CVE-2008-5220&search=CVE-2008-5220&filter=
- https://www.threatquarters.com/cves/CVE-2008-5220
- https://www.wafai.cn/vulnerabilities/CVE-2008-5220
- https://cve.komodosec.com/cve-list.php?search=quest&year=&has_exploit=&results_per_page=15&sort=cvss_score2&order=ascending&page_number=2386
