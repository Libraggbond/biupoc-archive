---
title: Symfony _fragment 接口远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: sensiolabs
product: Symfony
published: '2023-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-fC03-Rp4UJcRL-OxSbWD-1LjgNDR_t7cjbrtPFWiHulqWP494tSQ9-VJz2H84tCc3nEL7mHRwmP8sU3IcBFIwAc2hlPA96u-osn
references:
- https://avd.aliyun.com/detail?id=AVD-02021-0684
- https://blog.lexfo.fr/symfony-secret-fragment.html
- https://www.tenable.com/plugins/was/112685
- https://pentest-tools.com/vulnerabilities-exploits/symfony-fragment-default-key-rce_26032
- https://1dayluo.github.io/posts/history/synfony-rce-fen-xi
- https://github.com/ambionics/symfony-exploits
- https://www.acunetix.com/vulnerabilities/web/symfony-rce-via-weak-predictable-app_secret/
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/symphony.html
- https://blog.csdn.net/ss78901/article/details/152390617
- https://cn-sec.com/archives/3627184.html
---

# Symfony _fragment 接口远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-fC03-Rp4UJcRL-OxSbWD-1LjgNDR_t7cjbrtPFWiHulqWP494tSQ9-VJz2H84tCc3nEL7mHRwmP8sU3IcBFIwAc2hlPA96u-osn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Symfony
- **收录日期**：2023-09-11
- **PoC 状态**：Not yet public

## 描述

Symfony 是一个基于 PHP 开发的、用于快速开发现代 Web 应用程序的开源 MVC 框架。Symfony _fragment 接口存在远程代码执行漏洞， 攻击者可以利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-02021-0684
- https://blog.lexfo.fr/symfony-secret-fragment.html
- https://www.tenable.com/plugins/was/112685
- https://pentest-tools.com/vulnerabilities-exploits/symfony-fragment-default-key-rce_26032
- https://1dayluo.github.io/posts/history/synfony-rce-fen-xi
- https://github.com/ambionics/symfony-exploits
- https://www.acunetix.com/vulnerabilities/web/symfony-rce-via-weak-predictable-app_secret/
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/symphony.html
- https://blog.csdn.net/ss78901/article/details/152390617
- https://cn-sec.com/archives/3627184.html
