---
title: 月子会所ERP管理云平台 /Page/MicroMall/ashx/Handler.ashx 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 月子会所ERP管理云平台
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yYpoE-xelDPjmC5duY8wuvcJgZ23DWICjy7m0HHZ15J_KxHqsP4FrQ3ZmjJROTHqtouLasLJDI7axQuMe4Ggdcb77FaetYqJNnun9jcMDfEBl-4eGdJq6Secb4eH8l1ud0IC1Yt_vqPiug2vA-4
references:
- https://mrxn.net/jswz/mamabaohe-MicroMall-rce.html
- https://mrxn.net/jswz/mamabaohe-UpLoadHandler-rce.html
- https://mrxn.net/jswz/mamabaohe-ContractManager-rce.html
- https://mrxn.net/jswz/mamabaohe-ICManager-rce.html
- https://cn-sec.com/archives/3759044.html
- https://cn-sec.com/archives/3186864.html
- https://www.ddpoc.com/DVB-2021-2822.html
- https://mrxn.net/jswz/mamabaohe-UploadHandler-url-fileread.html
- https://mrxn.net/jswz/mamabaohe-ModuleUpHandler-rce.html
- https://mrxn.net/jswz/mamabaohe-UploadComponentHandler-rce.html
---

# 月子会所ERP管理云平台 /Page/MicroMall/ashx/Handler.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yYpoE-xelDPjmC5duY8wuvcJgZ23DWICjy7m0HHZ15J_KxHqsP4FrQ3ZmjJROTHqtouLasLJDI7axQuMe4Ggdcb77FaetYqJNnun9jcMDfEBl-4eGdJq6Secb4eH8l1ud0IC1Yt_vqPiug2vA-4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：月子会所ERP管理云平台
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

月子会所ERP管理云平台是一款用于月子会所管理的云平台系统。该平台的 /Page/MicroMall/ashx/Handler.ashx 接口存在文件上传漏洞，攻击者可以通过上传特制的ASP.NET文件（如webshell），执行恶意代码，从而获取服务器权限，导致系统安全受到严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/mamabaohe-MicroMall-rce.html
- https://mrxn.net/jswz/mamabaohe-UpLoadHandler-rce.html
- https://mrxn.net/jswz/mamabaohe-ContractManager-rce.html
- https://mrxn.net/jswz/mamabaohe-ICManager-rce.html
- https://cn-sec.com/archives/3759044.html
- https://cn-sec.com/archives/3186864.html
- https://www.ddpoc.com/DVB-2021-2822.html
- https://mrxn.net/jswz/mamabaohe-UploadHandler-url-fileread.html
- https://mrxn.net/jswz/mamabaohe-ModuleUpHandler-rce.html
- https://mrxn.net/jswz/mamabaohe-UploadComponentHandler-rce.html
