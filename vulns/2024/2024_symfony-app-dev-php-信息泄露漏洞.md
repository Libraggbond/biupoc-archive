---
title: Symfony app_dev.php 信息泄露漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: sensiolabs
product: Symfony
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/96pVhCAiG-qNBoI4jNl4KJcMMR9PfyjEWOPMoUNOSPdPHyKZLomkncdnpxTKiyNMDQ7t_QEzcKtt1YZTRJlCf9k
references:
- https://securitum.com/resources/pentest-chronicles/symfony-profiler-in-production-an-entry-point-for-sensitive-data-leaks-and-remote-code-execution/
- https://synacktiv.com/en/publications/looting-symfony-with-eos
- https://book.hacktricks.wiki/en/network-services-pentesting/pentesting-web/symphony.html
- https://www.tenable.com/plugins/was/113933
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Symfony/Symfony-app_dev.php%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.vaadata.com/fr/blog/securite-symfony-failles-attaques-et-bonnes-pratiques/
---

# Symfony app_dev.php 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/96pVhCAiG-qNBoI4jNl4KJcMMR9PfyjEWOPMoUNOSPdPHyKZLomkncdnpxTKiyNMDQ7t_QEzcKtt1YZTRJlCf9k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：Symfony
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

Symfony app_dev.php中存在信息泄露漏洞，此漏洞是由于应用程序对参数file数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://securitum.com/resources/pentest-chronicles/symfony-profiler-in-production-an-entry-point-for-sensitive-data-leaks-and-remote-code-execution/
- https://synacktiv.com/en/publications/looting-symfony-with-eos
- https://book.hacktricks.wiki/en/network-services-pentesting/pentesting-web/symphony.html
- https://www.tenable.com/plugins/was/113933
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Symfony/Symfony-app_dev.php%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.vaadata.com/fr/blog/securite-symfony-failles-attaques-et-bonnes-pratiques/
