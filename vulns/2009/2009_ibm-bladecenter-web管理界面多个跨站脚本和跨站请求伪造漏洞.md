---
title: IBM BladeCenter web管理界面多个跨站脚本和跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: ''
product: IBM BladeCenter
published: '2009-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F0wUKfqrqa_QTipKSUH9hkGWC6Y4HGccxEt8BPT5MaXW3P-_glLg8C1E5akqFPWKBFlcMdcxFoddENlxl7E3qBavwZo6IqATFpxR3TlWzrZml89s1tlFp9ACV4gwaoBCo6OijQ
references: []
---

# IBM BladeCenter web管理界面多个跨站脚本和跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F0wUKfqrqa_QTipKSUH9hkGWC6Y4HGccxEt8BPT5MaXW3P-_glLg8C1E5akqFPWKBFlcMdcxFoddENlxl7E3qBavwZo6IqATFpxR3TlWzrZml89s1tlFp9ACV4gwaoBCo6OijQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：IBM BladeCenter
- **收录日期**：2009-04-14
- **PoC 状态**：Not yet public

## 描述

IBM BladeCenter是美国IBM公司的系列高性能刀片服务器。 BladeCenter所使用的高级管理模块(AMM)的Web管理接口没有正确地过滤用户所提交的输入和请求。AMM的文件管理器未经任何过滤便在页面显示用户所提交的输入，如果通过认证的管理员访问了恶意URL的话就可能导致另一个跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
