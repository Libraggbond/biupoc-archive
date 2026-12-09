---
title: 月子会所ERP管理云平台 /Page/upload/AttachedHandler.ashx 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 月子会所ERP管理云平台
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F0qa4sQJZhbreH8zcEwpzQNRc1kRBpOcornQjneuRxkGPgBYRHD-z5vXEQEWBZAzr0fVqmPa08K5QNWAumifsWL-EEqoy8CMmn3Byx1-XwdN6S3mIY7aKwYw_N8bDE1JYOsEWyPENQFDtgxsTRA
references:
- https://mrxn.net/jswz/mamabaohe-AttachedHandler-rce.html
- https://cn-sec.com/archives/3279581.html
- https://deded.de/archives/5a4c1732-cf4f-4cc5-bd69-a843883c2ec5
- https://mrxn.net/jswz/mamabaohe-UpLoadHandler-rce.html
- https://www.ddpoc.com/DVB-2021-2822.html
- https://mrxn.net/jswz/mamabaohe-ModuleUpHandler-rce.html
---

# 月子会所ERP管理云平台 /Page/upload/AttachedHandler.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F0qa4sQJZhbreH8zcEwpzQNRc1kRBpOcornQjneuRxkGPgBYRHD-z5vXEQEWBZAzr0fVqmPa08K5QNWAumifsWL-EEqoy8CMmn3Byx1-XwdN6S3mIY7aKwYw_N8bDE1JYOsEWyPENQFDtgxsTRA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：月子会所ERP管理云平台
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

月子会所ERP管理云平台（武汉金同方科技有限公司「妈妈宝盒」系列）的 /Page/upload/AttachedHandler.ashx 接口存在文件上传漏洞，攻击者可通过带 url=/ 参数的POST请求上传ASPX格式恶意文件，服务器返回根目录下的文件路径，访问该路径即可执行恶意代码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/mamabaohe-AttachedHandler-rce.html
- https://cn-sec.com/archives/3279581.html
- https://deded.de/archives/5a4c1732-cf4f-4cc5-bd69-a843883c2ec5
- https://mrxn.net/jswz/mamabaohe-UpLoadHandler-rce.html
- https://www.ddpoc.com/DVB-2021-2822.html
- https://mrxn.net/jswz/mamabaohe-ModuleUpHandler-rce.html
