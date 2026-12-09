---
title: Node.js nghttp2 nghttp2_frame_altsvc_free空指针解引用漏洞
cve: ''
severity: 高危
type: Dos
vendor: ''
product: HTTP
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mGmlHXV5P-UeQRptKM2HC7An1UCJc51cgMZENPT7XaJ9RwAMtmAvZ7IbaQZVQ9cvX07S8fWTQhNjRv5Fb-PdcndfhWkaV4K15QsShlTgUlM2MF-f
references: []
---

# Node.js nghttp2 nghttp2_frame_altsvc_free空指针解引用漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mGmlHXV5P-UeQRptKM2HC7An1UCJc51cgMZENPT7XaJ9RwAMtmAvZ7IbaQZVQ9cvX07S8fWTQhNjRv5Fb-PdcndfhWkaV4K15QsShlTgUlM2MF-f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：HTTP
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

Node.js中存在拒绝服务漏洞。漏洞是有缺陷版本的nghttp2对来自客户端的ALTSVC帧处理不当造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
