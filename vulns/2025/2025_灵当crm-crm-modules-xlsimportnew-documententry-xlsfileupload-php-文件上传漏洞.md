---
title: 灵当CRM /crm/modules/XlsImportNew/documentEntry/XlsFileUpload.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2025
vendor: 灵当
product: 灵当CRM
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RW0vkgVYjGfJNpqH6YndI1jcyZP70xzFLt1fhirNf3qg9p3H9LAkBNiGWCHm7dRqymLg1u9jBVWzLcLOLa48dGIqb4I2l6TCxDYVZn16iTHumTT0hps5HAaLN9kV1uAs1McJOwEE70HLc6x1D7o
references:
- https://www.gm7.org/archives/20898
- https://ddpoc.com/DVB-2025-9523.html
- https://zone.ci/secarticles/wx/476846.html
- https://cn-sec.com/archives/4820954.html
- https://nosec.org/m/share/5893.html
- https://mrxn.net/jswz/51mis-upload-rce.html
---

# 灵当CRM /crm/modules/XlsImportNew/documentEntry/XlsFileUpload.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RW0vkgVYjGfJNpqH6YndI1jcyZP70xzFLt1fhirNf3qg9p3H9LAkBNiGWCHm7dRqymLg1u9jBVWzLcLOLa48dGIqb4I2l6TCxDYVZn16iTHumTT0hps5HAaLN9kV1uAs1McJOwEE70HLc6x1D7o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2025
- **影响产品**：灵当CRM
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

灵当CRM是一款企业客户关系管理系统。该漏洞存在于灵当CRM的XlsFileUpload.php路径，攻击者可以通过上传恶意PHP文件到目标服务器，获取服务器权限。该漏洞影响灵当CRM版本为≤ V8.6.3.3.11，漏洞利用细节已公开，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/20898
- https://ddpoc.com/DVB-2025-9523.html
- https://zone.ci/secarticles/wx/476846.html
- https://cn-sec.com/archives/4820954.html
- https://nosec.org/m/share/5893.html
- https://mrxn.net/jswz/51mis-upload-rce.html
