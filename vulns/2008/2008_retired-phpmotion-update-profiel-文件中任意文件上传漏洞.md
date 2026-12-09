---
title: 'RETIRED: PHPmotion ''update_profiel'' 文件中任意文件上传漏洞'
cve: ''
severity: 中危
type: 未授权访问
vendor: php
product: PHP
published: '2008-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SZI5XKsqq7D5lGHav8pNZgz9SjK-NnJzI84_EDk7O5dy2j630cq7ai6MRZJ13pJrWQ5QzD-1V_Kl1N-T3PE88QsS_bIGcxb-UtKWuixlR3fQ2Ns3X_iJdvY
references:
- https://www.exploit-db.com/exploits/5938
- https://karmainsecurity.com/vuln-23
- https://exchange.xforce.ibmcloud.com/vulnerabilities/43375
- https://cve.imfht.com/detail/CVE-2008-3117
- https://github.com/advisories/GHSA-prjg-c9x4-p593
---

# RETIRED: PHPmotion 'update_profiel' 文件中任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SZI5XKsqq7D5lGHav8pNZgz9SjK-NnJzI84_EDk7O5dy2j630cq7ai6MRZJ13pJrWQ5QzD-1V_Kl1N-T3PE88QsS_bIGcxb-UtKWuixlR3fQ2Ns3X_iJdvY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2008-07-11
- **PoC 状态**：Not yet public

## 描述

PHPmotion是一个基于php的视频分享网站，类似于Youtube。 PHPmotion 2.0及其早期版本的update_profile.php中存在无限制文件上传漏洞。远程攻击者通过上传一个具有 (1) image/gif, (2) image/jpeg, 或 (3) image/pjpeg内容种类的.php文件并通过提交对pictures/下文件的直接访问来访问此文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/5938
- https://karmainsecurity.com/vuln-23
- https://exchange.xforce.ibmcloud.com/vulnerabilities/43375
- https://cve.imfht.com/detail/CVE-2008-3117
- https://github.com/advisories/GHSA-prjg-c9x4-p593
