---
title: 联软安渡系统接口queryLinklnfo SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 联软安渡系统
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3HCtHX9_dyrOCwvyHdNlrww_M5w1OiNhpb93ymMVLq56wZ0E2CC62rIx8_VucM6BIWrKZ07SdNnuTe_e86ymha_c7wjbOWS7x-3FyGjS3SM
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%81%94%E8%BD%AF/%E8%81%94%E8%BD%AF%E5%AE%89%E6%B8%A1%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3queryLinklnfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815644980933468161
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
- https://rivers.chaitin.cn/blog/cqj64h90lnedo7thptng
- https://cn-sec.com/archives/3023334.html
- https://wiki.shikangsi.com/profile/440/?page=8
- https://t.me/s/Oracleimpact?before=1676
- https://www.scribd.com/document/886998583/Hw2024-08-06-%E5%BE%AE%E6%AD%A5%E9%AA%8C%E7%9C%9F%E6%BC%8F%E6%B4%9E%E6%83%85%E6%8A%A5%E5%90%88%E9%9B%86
---

# 联软安渡系统接口queryLinklnfo SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3HCtHX9_dyrOCwvyHdNlrww_M5w1OiNhpb93ymMVLq56wZ0E2CC62rIx8_VucM6BIWrKZ07SdNnuTe_e86ymha_c7wjbOWS7x-3FyGjS3SM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：联软安渡系统
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

联软安渡存在SQL注入漏洞。此漏洞是由于对address参数缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E8%81%94%E8%BD%AF/%E8%81%94%E8%BD%AF%E5%AE%89%E6%B8%A1%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3queryLinklnfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815644980933468161
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
- https://rivers.chaitin.cn/blog/cqj64h90lnedo7thptng
- https://cn-sec.com/archives/3023334.html
- https://wiki.shikangsi.com/profile/440/?page=8
- https://t.me/s/Oracleimpact?before=1676
- https://www.scribd.com/document/886998583/Hw2024-08-06-%E5%BE%AE%E6%AD%A5%E9%AA%8C%E7%9C%9F%E6%BC%8F%E6%B4%9E%E6%83%85%E6%8A%A5%E5%90%88%E9%9B%86
