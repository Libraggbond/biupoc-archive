---
title: Dotclear 'ecrire/images.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Dotclear
published: '2008-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ohjTW2NpFPdCgrlOu3Nmp3CTNDvdWA3D_GkN_V1zrmSxOCp_LwxLAl6qN4rIGpYa2lu67OLgkAq4UFhuuCm1a9mpZTSiD4uZhPaj7UCMxjM
references:
- https://www.threatquarters.com/cves/CVE-2008-3232
- https://github.com/advisories/ghsa-r592-jw3g-mc38
- https://www.cve.org/CVERecord?id=CVE-2008-3232
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2008-3232
- https://vuldb.com/zh/cve/CVE-2008-3232
- https://seclists.org/bugtraq/2008/Apr/
- https://xakep.ru/2008/04/17/43276/
---

# Dotclear 'ecrire/images.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ohjTW2NpFPdCgrlOu3Nmp3CTNDvdWA3D_GkN_V1zrmSxOCp_LwxLAl6qN4rIGpYa2lu67OLgkAq4UFhuuCm1a9mpZTSiD4uZhPaj7UCMxjM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Dotclear
- **收录日期**：2008-07-19
- **PoC 状态**：Not yet public

## 描述

Dotclear 是一个来自法国的博客软件。 Dotclear 1.2.7.1及其早期版本的ecrire/images.php中存在无限制文件上传漏洞。远程认证用户通过上传一个具有可执行扩展名的文件并通过对images的文件发送一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.threatquarters.com/cves/CVE-2008-3232
- https://github.com/advisories/ghsa-r592-jw3g-mc38
- https://www.cve.org/CVERecord?id=CVE-2008-3232
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2008-3232
- https://vuldb.com/zh/cve/CVE-2008-3232
- https://seclists.org/bugtraq/2008/Apr/
- https://xakep.ru/2008/04/17/43276/
