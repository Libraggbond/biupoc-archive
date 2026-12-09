---
title: Easy7综合管理平台 /file/uploadCheckImg 接口 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2023
vendor: ''
product: Easy7
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P1FOYqwQ25Aag6zl6j6uPPJYDZTV5QT3FOxizy1BOgDTQAp6XzfdLm4wl_3v1Jwxa-4DpBwCncKzdm2qEftbhSMjs67LXDf4LXJeKZApC8IOu4uor2kdIEzt0qW74oWyeg
references:
- https://mrxn.net/jswz/easy7-file-uploadCheckImg-rce.html
---

# Easy7综合管理平台 /file/uploadCheckImg 接口 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P1FOYqwQ25Aag6zl6j6uPPJYDZTV5QT3FOxizy1BOgDTQAp6XzfdLm4wl_3v1Jwxa-4DpBwCncKzdm2qEftbhSMjs67LXDf4LXJeKZApC8IOu4uor2kdIEzt0qW74oWyeg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2023
- **影响产品**：Easy7
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

天地伟业Easy7平台版软件已经是非常灵活的开放式平台，若充分利用平台兼容能力，将能很快把业内最新技术兼容进来，构建更强大的安防监控系。天地伟业Easy7视频监控综合管理平/file/uploadCheckImg接口存在前台的任意文件上传接口，可构造请求包，上传webshell文件并保存在任意路径，从而控制服务器。漏洞利用难度极低，可在未登录的状态下直接发送恶意请求包造成利用，可能被蠕虫、黑客组织批量利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-file-uploadCheckImg-rce.html
