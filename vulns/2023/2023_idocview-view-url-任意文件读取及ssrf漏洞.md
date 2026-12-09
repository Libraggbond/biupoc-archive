---
title: iDocview /view/url 任意文件读取及SSRF漏洞
cve: ''
severity: 高危
type: SSRF
vendor: ''
product: iDocview
published: '2023-12-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DHddJfTgT-cDVxSDcQ-Z-COfuAtJTK2gPfonMbg_pjjp24gn8ApeIu0rY2dC1gvUEfoCcZh8m9l1OHRrrH16g99Sw0d4q5HhmrY
references:
- https://stack.chaitin.com/vuldb/detail/359d7f43-1fc7-489c-8c75-0059ca604599
---

# iDocview /view/url 任意文件读取及SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DHddJfTgT-cDVxSDcQ-Z-COfuAtJTK2gPfonMbg_pjjp24gn8ApeIu0rY2dC1gvUEfoCcZh8m9l1OHRrrH16g99Sw0d4q5HhmrY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSRF
- **影响产品**：iDocview
- **收录日期**：2023-12-15
- **PoC 状态**：Not yet public

## 描述

iDocView是一个在线文档预览系统，iDocview /view/url 接口url参数存在SSRF漏洞，未授权的攻击者可以利用此接口读取服务器敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/359d7f43-1fc7-489c-8c75-0059ca604599
