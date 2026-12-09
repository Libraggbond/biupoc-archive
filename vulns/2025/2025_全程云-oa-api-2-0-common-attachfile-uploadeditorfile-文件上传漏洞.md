---
title: 全程云 /OA/api/2.0/Common/AttachFile/UploadEditorFile 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 全程云
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AKPFzKgysbW_wJkX8mWLogmcnegOfIgaW3Zi-NIFnCbn7us6VFG_TcZ-dEJAp2Dt9dT0l4T3XXhMRsgi3_vL6dTMe4qYuUsZQ5GhrfwE3BwcHgH5496joQdwY6naTUMSXQhO
references:
- https://cn-sec.com/archives/3106730.html
- https://cn-sec.com/archives/3143933.html
- https://blog.csdn.net/m0_73334898/article/details/142859388
- https://github.com/admin772/POC
- https://wiki.shikangsi.com/profile/1286/
---

# 全程云 /OA/api/2.0/Common/AttachFile/UploadEditorFile 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AKPFzKgysbW_wJkX8mWLogmcnegOfIgaW3Zi-NIFnCbn7us6VFG_TcZ-dEJAp2Dt9dT0l4T3XXhMRsgi3_vL6dTMe4qYuUsZQ5GhrfwE3BwcHgH5496joQdwY6naTUMSXQhO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：全程云
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

全程云是一款办公管理系统，该漏洞存在于其文件上传功能中。攻击者可以通过上传特制的ASP文件，执行恶意代码，实现服务器的远程控制，可能导致敏感信息泄露、数据篡改等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3106730.html
- https://cn-sec.com/archives/3143933.html
- https://blog.csdn.net/m0_73334898/article/details/142859388
- https://github.com/admin772/POC
- https://wiki.shikangsi.com/profile/1286/
