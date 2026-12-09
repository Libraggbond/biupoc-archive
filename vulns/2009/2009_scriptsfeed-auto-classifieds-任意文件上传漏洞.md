---
title: ScriptsFeed Auto Classifieds 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: ScriptsFeed Auto Classifieds
published: '2009-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ShSZU5cIr0-jhxZMNGjbHzJI1b3IyYQsysUIxQLHAX5OMJd4q2FP_-_A5itQgb-qtHhIW6U8tllxtgbbZMunRBinMO7_zgKoYsxPafBmNAE
references:
- https://www.exploit-db.com/exploits/7111
- https://cxsecurity.com/cveproduct/9289/15154/auto_classifieds/
- https://www.threatquarters.com/cves/CVE-2008-6944
- https://cve.imfht.com/detail/CVE-2008-6944
- https://cve.imfht.com/detail/CVE-2008-6944?lang=en
- https://www.securitylab.ru/vulnerability/363175.php
---

# ScriptsFeed Auto Classifieds 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ShSZU5cIr0-jhxZMNGjbHzJI1b3IyYQsysUIxQLHAX5OMJd4q2FP_-_A5itQgb-qtHhIW6U8tllxtgbbZMunRBinMO7_zgKoYsxPafBmNAE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：ScriptsFeed Auto Classifieds
- **收录日期**：2009-08-12
- **PoC 状态**：Not yet public

## 描述

ScriptsFeed Auto Classifieds的任意文件上传漏洞。 远程认证用户通过上传一个具有例如logo那样的可执行扩展名的一个文件并向cars_images/的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/7111
- https://cxsecurity.com/cveproduct/9289/15154/auto_classifieds/
- https://www.threatquarters.com/cves/CVE-2008-6944
- https://cve.imfht.com/detail/CVE-2008-6944
- https://cve.imfht.com/detail/CVE-2008-6944?lang=en
- https://www.securitylab.ru/vulnerability/363175.php
