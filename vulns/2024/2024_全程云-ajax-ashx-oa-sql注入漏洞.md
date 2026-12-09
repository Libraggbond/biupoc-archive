---
title: 全程云 ajax.ashx OA SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 全程云
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SDmKL8YvRYit1nNPMCYV6VhYbFxC2qsjoq_hsR3urVhEN7v0F4QGW2-lsqj5WzBs0egD7FzziwP86d1Wwk52u1A
references:
- https://cn-sec.com/archives/2370918.html
- https://cn-sec.com/archives/2323904.html
- https://www.mhtsec.com/334/
- https://stack.chaitin.com/poc/detail/4663
- https://github.com/adysec/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA__ajax.ashxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://blog.csdn.net/waxcj/article/details/135420362
- https://cn-sec.com/archives/tag/%E5%85%A8%E7%A8%8B%E4%BA%91oa
---

# 全程云 ajax.ashx OA SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SDmKL8YvRYit1nNPMCYV6VhYbFxC2qsjoq_hsR3urVhEN7v0F4QGW2-lsqj5WzBs0egD7FzziwP86d1Wwk52u1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：全程云
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

全程云OA中存在SQL注入漏洞，此漏洞是由于未充分验证用户输入ajax.ashx的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2370918.html
- https://cn-sec.com/archives/2323904.html
- https://www.mhtsec.com/334/
- https://stack.chaitin.com/poc/detail/4663
- https://github.com/adysec/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA__ajax.ashxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://blog.csdn.net/waxcj/article/details/135420362
- https://cn-sec.com/archives/tag/%E5%85%A8%E7%A8%8B%E4%BA%91oa
