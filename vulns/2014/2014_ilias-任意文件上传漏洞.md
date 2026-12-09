---
title: ILIAS 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: ILIAS
published: '2014-03-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xVbrILuRaD2oCf8TovQ7lZtzBEZzn_FY1kyTFnmmI11pQSRKjdZEAYmZtIeD8-_PuwiD05_URfR5
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-2088
- https://vuldb.com/vuln/265768
- https://insinuator.net/2024/05/security-advisory-achieving-php-code-execution-in-ilias-elearning-lms-before-v7-30-v8-11-v9-1/
- https://sec-consult.com/vulnerability-lab/advisory/multiple-critical-vulnerabilities-in-ilias-elearning-platform/
- https://srlabs.de/blog/breaking-ilias-part-2-three-to-rce
- https://avd.aliyun.com/detail?id=AVD-2023-36486
- https://nvd.nist.gov/vuln/detail/CVE-2014-2089
- https://www.softscheck.com/en/blog/ilias-rce/
- https://zone.ci/aliyun/ali_nvd/196196.html
---

# ILIAS 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xVbrILuRaD2oCf8TovQ7lZtzBEZzn_FY1kyTFnmmI11pQSRKjdZEAYmZtIeD8-_PuwiD05_URfR5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：ILIAS
- **收录日期**：2014-03-03
- **PoC 状态**：Not yet public

## 描述

ILIAS是ILIAS团队开发的一套基于Web的学习管理系统。该系统包含课程管理、文件共享、即时对话等模块。 ILIAS 4.4.1版本中的ilias.php脚本存在任意文件上传漏洞。远程攻击者可通过上传PHP文件，并访问该文件利用该漏洞执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2014-2088
- https://vuldb.com/vuln/265768
- https://insinuator.net/2024/05/security-advisory-achieving-php-code-execution-in-ilias-elearning-lms-before-v7-30-v8-11-v9-1/
- https://sec-consult.com/vulnerability-lab/advisory/multiple-critical-vulnerabilities-in-ilias-elearning-platform/
- https://srlabs.de/blog/breaking-ilias-part-2-three-to-rce
- https://avd.aliyun.com/detail?id=AVD-2023-36486
- https://nvd.nist.gov/vuln/detail/CVE-2014-2089
- https://www.softscheck.com/en/blog/ilias-rce/
- https://zone.ci/aliyun/ali_nvd/196196.html
