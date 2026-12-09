---
title: 索贝融媒体系统 upload存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 索贝
product: 索贝融媒体系统
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P9f1sbXoINerttCgf7vnHq5cSGBVJaJ6dg2kIDGidPlVRhY76rgu4y6jorLAPROafuQVIrWRr8SvSmkK1ieTUKtOsMjvm3fTr1l1SoNiJrqW0wcj2g
references:
- https://www.ddpoc.com/DVB-2025-9632.html
- https://cn-sec.com/archives/4363177.html
- https://cn-sec.com/archives/4360629.html
- https://mrxn.net/jswz/sobey-watermark-upload-rce.html
- https://mrxn.net/record/202508
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/eeeeeeeeee-code/POC
- https://cn-sec.com/archives/4261427.html
---

# 索贝融媒体系统 upload存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P9f1sbXoINerttCgf7vnHq5cSGBVJaJ6dg2kIDGidPlVRhY76rgu4y6jorLAPROafuQVIrWRr8SvSmkK1ieTUKtOsMjvm3fTr1l1SoNiJrqW0wcj2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：索贝融媒体系统
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

索贝融媒体产品为各级电视台和媒体机构打造的一套集互联网和电视融合生产的解决方案。在/upload接口存在任意文件上传漏洞，攻击者可通过该接口上传可执行文件进一步获取系统信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9632.html
- https://cn-sec.com/archives/4363177.html
- https://cn-sec.com/archives/4360629.html
- https://mrxn.net/jswz/sobey-watermark-upload-rce.html
- https://mrxn.net/record/202508
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/eeeeeeeeee-code/POC
- https://cn-sec.com/archives/4261427.html
