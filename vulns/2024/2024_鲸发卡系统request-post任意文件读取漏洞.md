---
title: 鲸发卡系统request_post任意文件读取漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: ''
product: 鲸发卡系统
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ctl7ZQkd9iAbPjDTKRsk2QcHXxgluKtsleQtZ9W1TlRKNt8U78Ls_qnbJSGLw_OSotdc2a_NIs52HdNGP2BAcK7seiJV8yPq5-wBGAfL
references:
- https://cn-sec.com/archives/3140819.html
- https://cn-sec.com/archives/2942568.html
- https://www.secevery.com/toBugInfo?id=1813372578308464641
- https://blog.csdn.net/m0_46381222/article/details/143139703
- https://www.ddpoc.com/DVB-2024-7436.html
- https://blog.csdn.net/xc_214/article/details/142549837
---

# 鲸发卡系统request_post任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ctl7ZQkd9iAbPjDTKRsk2QcHXxgluKtsleQtZ9W1TlRKNt8U78Ls_qnbJSGLw_OSotdc2a_NIs52HdNGP2BAcK7seiJV8yPq5-wBGAfL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：鲸发卡系统
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

鲸发卡系统存在任意文件读取漏洞，该漏洞是由于request_post接口对用户发送的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3140819.html
- https://cn-sec.com/archives/2942568.html
- https://www.secevery.com/toBugInfo?id=1813372578308464641
- https://blog.csdn.net/m0_46381222/article/details/143139703
- https://www.ddpoc.com/DVB-2024-7436.html
- https://blog.csdn.net/xc_214/article/details/142549837
