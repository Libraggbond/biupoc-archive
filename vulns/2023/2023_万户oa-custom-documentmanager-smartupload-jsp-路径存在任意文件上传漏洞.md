---
title: 万户OA /custom_documentmanager/smartUpload.jsp 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 万户
product: 万户OA
published: '2023-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ie328jN--mFuDvItZvtH4v8Tk3gtXOZ3fdYWfTZQRQQgkFZlWxdhIgYFS_IJDXFypv-icrPERBJMgeOn4bX5azgFkOdjmJkYqOmLBIq1ZTe8w9xBpXnvrQG0qiTLyeWid8ylRFaTxKEaGmsVsloiLA
references:
- https://stack.chaitin.com/vuldb/detail/984f1e28-95f4-4070-b11c-ce1a1a178cfd
---

# 万户OA /custom_documentmanager/smartUpload.jsp 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ie328jN--mFuDvItZvtH4v8Tk3gtXOZ3fdYWfTZQRQQgkFZlWxdhIgYFS_IJDXFypv-icrPERBJMgeOn4bX5azgFkOdjmJkYqOmLBIq1ZTe8w9xBpXnvrQG0qiTLyeWid8ylRFaTxKEaGmsVsloiLA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：万户OA
- **收录日期**：2023-09-11
- **PoC 状态**：Not yet public

## 描述

安装在windows系统的ezOFFICE，文件/defaultroot/govezoffice/custom_documentmanager/smartUpload.jsp的fileType参数可以控制文件后缀，如果后缀为jsp%20，可以绕过代码检查上传jsp文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/984f1e28-95f4-4070-b11c-ce1a1a178cfd
