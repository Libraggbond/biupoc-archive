---
title: Tizag Countdown Creater 'process.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Tizag Countdown Creater
published: '2009-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/32OPgs3z6RYYBRqZaz8rGhbK21NnvC0naZ1hXqxcDMN-zYR7YeYHcbXs4iUry-l8xyuYpSOigaJAysvaKmzFHcAaQAeLX8AmtetpDPkig5tngWxS6DvECCo
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6492
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47129
- https://cve.imfht.com/detail/CVE-2008-6492?lang=en
- https://www.exploit-db.com/exploits/7354
- https://cve.cert.hr/?vendor=tizag
---

# Tizag Countdown Creater 'process.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/32OPgs3z6RYYBRqZaz8rGhbK21NnvC0naZ1hXqxcDMN-zYR7YeYHcbXs4iUry-l8xyuYpSOigaJAysvaKmzFHcAaQAeLX8AmtetpDPkig5tngWxS6DvECCo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Tizag Countdown Creater
- **收录日期**：2009-03-20
- **PoC 状态**：Not yet public

## 描述

Tizag Countdown Creato是一款倒计时任务管理工具程序。 Tizag Countdown Creator 3版本的process.php中存在无限制文件上传漏洞。远程攻击者通过上传一个具有可执行文件名的文件，并通过提交一个对pics/的文件的直接请求访问该上传文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6492
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47129
- https://cve.imfht.com/detail/CVE-2008-6492?lang=en
- https://www.exploit-db.com/exploits/7354
- https://cve.cert.hr/?vendor=tizag
