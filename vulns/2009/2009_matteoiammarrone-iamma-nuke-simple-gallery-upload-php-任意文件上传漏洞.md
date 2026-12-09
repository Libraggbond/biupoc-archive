---
title: .Matteoiammarrone Iamma Nuke Simple Gallery 'upload.php ' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: .Matteoiammarrone Iamma Nuke Simple Gallery
published: '2009-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MavaqQR9ycQZZzwsR1XDs-vNmVlkVwhHtp9JarbeHicPUbWTkVN67Lnv78IBnUXLiy33xi7piQ3-oRME5dPEJpwJWEnW12adtTZQsGg9uDTceMNP3skwEFMEDjtcn5-giSzX_dkU_yQQCw
references:
- https://cve.imfht.com/detail/CVE-2008-6084
- https://neosense.com/exploits/show/6803
- https://cve.imfht.com/detail/CVE-2008-6084?lang=en
---

# .Matteoiammarrone Iamma Nuke Simple Gallery 'upload.php ' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MavaqQR9ycQZZzwsR1XDs-vNmVlkVwhHtp9JarbeHicPUbWTkVN67Lnv78IBnUXLiy33xi7piQ3-oRME5dPEJpwJWEnW12adtTZQsGg9uDTceMNP3skwEFMEDjtcn5-giSzX_dkU_yQQCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：.Matteoiammarrone Iamma Nuke Simple Gallery
- **收录日期**：2009-02-06
- **PoC 状态**：Not yet public

## 描述

Iamma Simple Gallery 1.0和2.0版本中的pages/download.php存在未限制文件上传漏洞。远程攻击者可以通过先上传一个带有可执行性扩展名的文件，然后再借助一个对上传目录中的文件的直接请求来访问它，从而实现任意的PHP代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2008-6084
- https://neosense.com/exploits/show/6803
- https://cve.imfht.com/detail/CVE-2008-6084?lang=en
