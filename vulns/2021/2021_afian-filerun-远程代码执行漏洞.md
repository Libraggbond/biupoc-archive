---
title: Afian FileRun 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: FileRun
published: '2021-10-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eUbGZ9zJeXOAqSnZk21xXP8zm0-gYokPhqzr1MyNcqJHsG20e6fY_VliSoItf53ikLYx5UD115_IP7fF5T9KMZQ
references:
- https://avd.aliyun.com/detail?id=AVD-2022-30470
- https://www.exploit-db.com/exploits/50313
- https://nvd.nist.gov/vuln/detail/CVE-2021-35504
- https://nvd.nist.gov/vuln/detail/CVE-2021-35505
- https://nvd.nist.gov/vuln/detail/CVE-2022-30470
- https://github.com/advisories/GHSA-pr28-96w5-x46p
- https://syntegris-sec.github.io/filerun-advisory
- https://avd.aliyun.com/detail?id=AVD-2023-28875
---

# Afian FileRun 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eUbGZ9zJeXOAqSnZk21xXP8zm0-gYokPhqzr1MyNcqJHsG20e6fY_VliSoItf53ikLYx5UD115_IP7fF5T9KMZQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：FileRun
- **收录日期**：2021-10-05
- **PoC 状态**：Not yet public

## 描述

Afian FileRun是一个功能齐全的基于 Web 的文件管理器。 Afian FileRun 2021.03.26 存在安全漏洞，该漏洞允许通过ffmpeg二进制文件的Check Path值执行远程代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-30470
- https://www.exploit-db.com/exploits/50313
- https://nvd.nist.gov/vuln/detail/CVE-2021-35504
- https://nvd.nist.gov/vuln/detail/CVE-2021-35505
- https://nvd.nist.gov/vuln/detail/CVE-2022-30470
- https://github.com/advisories/GHSA-pr28-96w5-x46p
- https://syntegris-sec.github.io/filerun-advisory
- https://avd.aliyun.com/detail?id=AVD-2023-28875
