---
title: WikkiTikkiTavi 'upload.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: WikkiTikkiTavi
published: '2009-02-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eG9X3F7ERyMgyXeaFiYC3S7oFLQwJmNdZo9T4Po37GGueGp-e6BYF0BnRUo3XaRu_0x761eAmzMiAIMYN1hau3_qiLjMuAknYSUN
references:
- https://cve.imfht.com/detail/CVE-2009-0602?lang=en
- https://cxsecurity.com/cveproduct/2566/wikkitikkitavi/
- https://www.threatquarters.com/cves/CVE-2009-0602
- https://cve.cert.hr/?vendor=wikkitikkitavi
- https://feedly.com/cve/vendors/php?page=18
- https://cve.komodosec.com/cve-list.php?cvss_score_range=&search=&page_number=2352&sort_by=cvss_score3&order=ascending&sort=publish_date
---

# WikkiTikkiTavi 'upload.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eG9X3F7ERyMgyXeaFiYC3S7oFLQwJmNdZo9T4Po37GGueGp-e6BYF0BnRUo3XaRu_0x761eAmzMiAIMYN1hau3_qiLjMuAknYSUN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WikkiTikkiTavi
- **收录日期**：2009-02-17
- **PoC 状态**：Not yet public

## 描述

WikkiTikkiTavi是一个脚本引擎，能运行在Wiki网站上的PHP脚本。WikkiTikkiTavi 1.11版本的upload.php中存在无限制文件上传漏洞。远程攻击者可以借助上传一个具有可执行扩展名的文件并对img/的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2009-0602?lang=en
- https://cxsecurity.com/cveproduct/2566/wikkitikkitavi/
- https://www.threatquarters.com/cves/CVE-2009-0602
- https://cve.cert.hr/?vendor=wikkitikkitavi
- https://feedly.com/cve/vendors/php?page=18
- https://cve.komodosec.com/cve-list.php?cvss_score_range=&search=&page_number=2352&sort_by=cvss_score3&order=ascending&sort=publish_date
