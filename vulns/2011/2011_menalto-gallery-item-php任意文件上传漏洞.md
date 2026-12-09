---
title: Menalto Gallery item.php任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Menalto Gallery
published: '2011-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/he0G7lpGvroPtawwmzZlMZP5OJNZLfYa_D0eiNmZ4X5lfwBECNqyXGUuZbopRdqQdbwSAiluio9rooVLYuh9xnuSWA334-AURbim
references:
- https://www.cvedetails.com/cve/CVE-2010-4353/
- https://nvd.nist.gov/vuln/detail/CVE-2010-4353
- https://www.cve.org/CVERecord?id=CVE-2010-4353
- https://security-tracker.debian.org/tracker/CVE-2010-4353
- https://www.cnvd.org.cn/patchInfo/show/18093
- https://zone.ci/aliyun/ali_nvd/215597.html
- http://gallery.menalto.com/gallery_2.2.4_released
---

# Menalto Gallery item.php任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/he0G7lpGvroPtawwmzZlMZP5OJNZLfYa_D0eiNmZ4X5lfwBECNqyXGUuZbopRdqQdbwSAiluio9rooVLYuh9xnuSWA334-AURbim) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Menalto Gallery
- **收录日期**：2011-01-25
- **PoC 状态**：Not yet public

## 描述

Menalto Gallery是一个基于网络的非常有名的免费开源图库相册程序，功能非常强大。 Menalto Gallery 3.0之前及beta版本中的modules/gallery/models/item.php中存在无限制文件上传漏洞。带有上传权限的远程认证用户可以通过上传带有可执行扩展名的文件，并借助对未明目录中文件的直接请求访问该文件，导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cvedetails.com/cve/CVE-2010-4353/
- https://nvd.nist.gov/vuln/detail/CVE-2010-4353
- https://www.cve.org/CVERecord?id=CVE-2010-4353
- https://security-tracker.debian.org/tracker/CVE-2010-4353
- https://www.cnvd.org.cn/patchInfo/show/18093
- https://zone.ci/aliyun/ali_nvd/215597.html
- http://gallery.menalto.com/gallery_2.2.4_released
