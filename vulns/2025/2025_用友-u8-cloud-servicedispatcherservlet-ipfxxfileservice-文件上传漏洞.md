---
title: 用友 U8 Cloud /ServiceDispatcherServlet IPFxxFileService 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友U8 Cloud
published: '2025-10-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RtD9RGFdcbxfVboVLcp53eHB8zjRVI4OMrKGI723eav0NnTK320Gl8bOT9AGFVQkajXSAYt7mduTPS7cwOugADhGdIJzetH0qusz9rBkpeU5ejPhhaeK2YTxyriz5LE-
references:
- https://www.cnblogs.com/Domren/articles/19242469
- https://dev.to/sharon_42e16b8da44dabde6d/critical-file-upload-vulnerability-in-yonyou-u8-cloud-ipfxxfileservice-22k1
- https://cn-sec.com/archives/4921912.html
- https://cn-sec.com/archives/4700753.html
- https://github.com/adeljck/YongYou-Exploit
---

# 用友 U8 Cloud /ServiceDispatcherServlet IPFxxFileService 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RtD9RGFdcbxfVboVLcp53eHB8zjRVI4OMrKGI723eav0NnTK320Gl8bOT9AGFVQkajXSAYt7mduTPS7cwOugADhGdIJzetH0qusz9rBkpeU5ejPhhaeK2YTxyriz5LE-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-10-10
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud是一款面向成长型、创新型企业的云ERP系统，提供企业级云ERP整体解决方案。用友U8Cloud的IPFxxFileService接口存在文件上传漏洞，由于其上传功能未对上传内容进行严格校验，攻击者可实现任意文件上传并获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/Domren/articles/19242469
- https://dev.to/sharon_42e16b8da44dabde6d/critical-file-upload-vulnerability-in-yonyou-u8-cloud-ipfxxfileservice-22k1
- https://cn-sec.com/archives/4921912.html
- https://cn-sec.com/archives/4700753.html
- https://github.com/adeljck/YongYou-Exploit
