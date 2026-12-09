---
title: 天问物业ERP系统UEditor编辑器存在前台任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 天问
product: 天问物业ERP系统
published: '2024-02-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FN20tMLvAOf7QdAvQ3p08nW_9TITR2akdB0cNuYX1_FOsXgSgzWTkXKOnr_So5gVAOGUBl9ShgcOkWFccg_atgx0AGbJKFxTE7CgLKdm96GPzgpM9tdMF0aHPaxnvf3R2j-7zg
references:
- https://www.ddpoc.com/DVB-2024-6110.html
---

# 天问物业ERP系统UEditor编辑器存在前台任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FN20tMLvAOf7QdAvQ3p08nW_9TITR2akdB0cNuYX1_FOsXgSgzWTkXKOnr_So5gVAOGUBl9ShgcOkWFccg_atgx0AGbJKFxTE7CgLKdm96GPzgpM9tdMF0aHPaxnvf3R2j-7zg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：天问物业ERP系统
- **收录日期**：2024-02-02
- **PoC 状态**：Not yet public

## 描述

天问物业ERP系统使用了UEditor编辑器，Ueditor是百度开发的一个网站编辑器，目前已经不对其进行后续开发和更新，该漏洞只存在于该编辑器的.net版本。其他的php,jsp,asp版本不受此UEditor的漏洞的影响，.net存在任意文件上传，绕过文件格式的限制，在获取远程资源的时候并没有对远程文件的格式进行严格的过滤与判断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6110.html
