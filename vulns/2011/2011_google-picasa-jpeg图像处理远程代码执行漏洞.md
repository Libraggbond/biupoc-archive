---
title: Google Picasa JPEG图像处理远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Google Picasa
published: '2011-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yws-JmjfngzWHwxjrWXCGPCBjwBl33Ur0kBKr8bqCJEaO1Z6la5E6rwZK9SIrZkTsIbi43V3OeiZz0lf893VFU8OA30H2cGCWFgzztBcv3P8
references:
- https://www.hkcert.org/tc/security-bulletin/google-picasa-jpeg-image-processing-code-execution-vulnerability
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2011/msvr11-008
- https://www.hkcert.org/security-bulletin/google-picasa-jpeg-image-processing-code-execution-vulnerability
- https://learn.microsoft.com/en-us/security-updates/vulnerabilityresearchadvisories/2011/msvr11-008
- https://www.tenable.com/plugins/nessus/65925
- http://www.secdoctor.com/html/wlrqffzx/13875.html
- https://www.tenable.com/plugins/nessus/71897
---

# Google Picasa JPEG图像处理远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yws-JmjfngzWHwxjrWXCGPCBjwBl33Ur0kBKr8bqCJEaO1Z6la5E6rwZK9SIrZkTsIbi43V3OeiZz0lf893VFU8OA30H2cGCWFgzztBcv3P8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Google Picasa
- **收录日期**：2011-07-29
- **PoC 状态**：Not yet public

## 描述

Google Picasa是美国谷歌（Google）公司的一套免费的图片管理工具。该工具可协助用户在计算机上查找、修改和共享图片。 Google Picasa在处理JPEG图像的实现上存在远程代码执行漏洞，远程攻击者可利用此漏洞以当前用户权限执行任意代码，造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/google-picasa-jpeg-image-processing-code-execution-vulnerability
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2011/msvr11-008
- https://www.hkcert.org/security-bulletin/google-picasa-jpeg-image-processing-code-execution-vulnerability
- https://learn.microsoft.com/en-us/security-updates/vulnerabilityresearchadvisories/2011/msvr11-008
- https://www.tenable.com/plugins/nessus/65925
- http://www.secdoctor.com/html/wlrqffzx/13875.html
- https://www.tenable.com/plugins/nessus/71897
