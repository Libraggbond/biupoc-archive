---
title: 用友GRP-U8 PayReturnForWcp XXE漏洞
cve: ''
severity: 高危
type: XML注入
vendor: 用友
product: 用友GRP-U8
published: '2025-03-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7QI-d0XbTpKWOO2ZTQp4cCQ5DAWvAbXbSsX2HpbND2zZwU7ctaRBRNw-5E2jdjExXN-bqVvpbCA4-7Muty_4
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/hxyue/POC1/blob/main/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8899.html
- https://buaq.net/go-198832.html
- https://github.com/zan8in/wy876-POC
- https://cn-sec.com/archives/tag/grp/page/6
- https://blog.csdn.net/qq_36618918/article/details/135462664
---

# 用友GRP-U8 PayReturnForWcp XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7QI-d0XbTpKWOO2ZTQp4cCQ5DAWvAbXbSsX2HpbND2zZwU7ctaRBRNw-5E2jdjExXN-bqVvpbCA4-7Muty_4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：用友GRP-U8
- **收录日期**：2025-03-03
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8行政事业财务管理软件是用友公司专注于国家电子政务事业，基于云计算技术所推出的新一代产品，是我国行政事业财务领域最专业的政府财务管理软件。通过构造XML内容，导致可加载恶意外部文件和代码，造成任意文件读取，命令执行、内网端口扫描、攻击内网网站、发起Dos攻击等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/hxyue/POC1/blob/main/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8899.html
- https://buaq.net/go-198832.html
- https://github.com/zan8in/wy876-POC
- https://cn-sec.com/archives/tag/grp/page/6
- https://blog.csdn.net/qq_36618918/article/details/135462664
