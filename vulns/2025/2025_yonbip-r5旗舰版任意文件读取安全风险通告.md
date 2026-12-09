---
title: YonBIP R5旗舰版任意文件读取安全风险通告
cve: ''
severity: 高危
type: ''
vendor: ''
product: YonBIP R5旗舰版
published: '2025-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F0XW3AYZYJjYwI3yJkJqHhuKKoebPc2Tj2Ez6-aKBBWrCDxkPdVn6Ktm3k69936_DcTdy37hjPEvYmy75LDK42B_yWvfOdtu4P9yWHlQRIIn
references:
- https://www.ufida168.com/case_detail/4106.html
- https://cn-sec.com/archives/3394914.html
- https://cn-sec.com/archives/3418751.html
- https://blog.csdn.net/IDHALASHAO/article/details/143888750
- https://www.ufida168.com/support/1595245675881263104-40-10.html
- https://cn-sec.com/archives/tag/yonbip
---

# YonBIP R5旗舰版任意文件读取安全风险通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F0XW3AYZYJjYwI3yJkJqHhuKKoebPc2Tj2Ez6-aKBBWrCDxkPdVn6Ktm3k69936_DcTdy37hjPEvYmy75LDK42B_yWvfOdtu4P9yWHlQRIIn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：YonBIP R5旗舰版
- **收录日期**：2025-06-12
- **PoC 状态**：Not yet public

## 描述

YonBIP&nbsp;R5旗舰版使用的Lua脚本(Nginx)由于不安全设计，存在路径穿越漏洞。攻击者可以利用该漏洞实现任意文件读取，从而导致信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/4106.html
- https://cn-sec.com/archives/3394914.html
- https://cn-sec.com/archives/3418751.html
- https://blog.csdn.net/IDHALASHAO/article/details/143888750
- https://www.ufida168.com/support/1595245675881263104-40-10.html
- https://cn-sec.com/archives/tag/yonbip
