---
title: PlanetGallery 'gallery_admin.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: PlanetGallery
published: '2006-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MyyIyJ8shKbS4gMKPZnmpNf1HdZiKwb58zlG3tqy1424COap_yJa2Wrdg61gL3Y3u2ecggNcNf2nhSixryDBw3oDHuvPDGd95h8lRLgZHQ
references:
- https://www.hzshgx.com/jsfa/zxbd/6121.html
- https://exchange.xforce.ibmcloud.com/vulnerabilities/27858
- https://github.com/advisories/GHSA-m87j-vgcj-h3gf
- https://www.redteam-pentesting.de/en/advisories/rt-sa-2006-006/
- https://www.threatquarters.com/cves/CVE-2006-3676
- https://zone.ci/e/tags/index.php?page=293&tagname=cnvd&line=25&tempid=11
---

# PlanetGallery 'gallery_admin.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MyyIyJ8shKbS4gMKPZnmpNf1HdZiKwb58zlG3tqy1424COap_yJa2Wrdg61gL3Y3u2ecggNcNf2nhSixryDBw3oDHuvPDGd95h8lRLgZHQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：PlanetGallery
- **收录日期**：2006-07-24
- **PoC 状态**：Not yet public

## 描述

PlanetGallery是一个商业PHP脚本，用于发布图库、显示图片描述等。 PlanetGallery在匹配上传文件的名字时存在漏洞，远程攻击者可能利用此漏洞上传可执行的脚本文件从而在服务器上执行任意命令。 PlanetGallery的admin/gallery_admin.php文件中存在错误的正则表达式： 193 $allow_file_types = 'gif|jpg|jpeg|png|bmp'; [...] 197 if (preg_match('#\.'.$allow_file_types.'?#i', $_FILES['grafik']['name'][$i])) { [...] 每个$_FILES['grafik']['name'][$i]变量都包含有上传文件的文件名。仅带有$allow_file_types中所提供的文件名扩展的图形是允许的，但正则表达式还匹配了类似于example.png.php的文件，Webserver将这类文件解释为PHP脚本。这就允许攻击者上传并执行任意PHP脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hzshgx.com/jsfa/zxbd/6121.html
- https://exchange.xforce.ibmcloud.com/vulnerabilities/27858
- https://github.com/advisories/GHSA-m87j-vgcj-h3gf
- https://www.redteam-pentesting.de/en/advisories/rt-sa-2006-006/
- https://www.threatquarters.com/cves/CVE-2006-3676
- https://zone.ci/e/tags/index.php?page=293&tagname=cnvd&line=25&tempid=11
