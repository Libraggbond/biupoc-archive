---
title: Sensio Labs Twig 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Sensio Labs Twig
published: '2015-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vo2-cv8Ati8MPxaPJaiRZ0gDCE_nJGsowx5XKrokC0cCaJk_JJZXVH2JKBShphGtzlMGlqC7MFyc1j60dgR-3MVmies
references:
- https://cve.imfht.com/detail/CVE-2015-7809
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-11212
- https://avd.aliyun.com/detail?id=AVD-2015-7809
- https://www.oscs1024.com/hd/MPS-2015-5648
- https://cve.imfht.com/poc_detail/3ad2b6a2c969c83e95c2c017a1dc85bc0f251543?lang=en
- https://www.miggo.io/vulnerability-database/cve/CVE-2015-7809
- https://avd.aliyun.com/detail?id=AVD-2022-23614
- https://symfony.com/blog/security-release-twig-1-20-0
- https://advisories.gitlab.com/pkg/composer/twig/twig/
- https://nvd.nist.gov/vuln/detail/CVE-2022-23614
---

# Sensio Labs Twig 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vo2-cv8Ati8MPxaPJaiRZ0gDCE_nJGsowx5XKrokC0cCaJk_JJZXVH2JKBShphGtzlMGlqC7MFyc1j60dgR-3MVmies) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Sensio Labs Twig
- **收录日期**：2015-11-07
- **PoC 状态**：Not yet public

## 描述

Sensio Labs Twig是法国Sensio Labs公司的一个PHP模板引擎，它允许开发人员自定义标签和过滤器，并创建DSL。 Sensio Labs Twig 1.20.0之前版本的Template.php文件中的‘displayBlock’函数存在安全漏洞。当程序启用Sandbox模式时，远程攻击者可借助模板中的‘_self’变量利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2015-7809
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-11212
- https://avd.aliyun.com/detail?id=AVD-2015-7809
- https://www.oscs1024.com/hd/MPS-2015-5648
- https://cve.imfht.com/poc_detail/3ad2b6a2c969c83e95c2c017a1dc85bc0f251543?lang=en
- https://www.miggo.io/vulnerability-database/cve/CVE-2015-7809
- https://avd.aliyun.com/detail?id=AVD-2022-23614
- https://symfony.com/blog/security-release-twig-1-20-0
- https://advisories.gitlab.com/pkg/composer/twig/twig/
- https://nvd.nist.gov/vuln/detail/CVE-2022-23614
