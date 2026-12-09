---
title: 亿赛通 SecretKeyService SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: SecretKeyService
published: '2024-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LfoucBBqWy2GDaQFOGvWrX9aXVYx96rN2iOoQEfjOg6OJW5DskLASg4ZASeiGR0hhR-BFlnCKTXt3p3jN0EOEhst0Seg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSecretKeyService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7107.html
- https://www.secevery.com/toBugInfo?id=1823279260299862018
- https://cn-sec.com/archives/3056083.html
- https://www.yingjikeji.cn/sys-nd/660.html
---

# 亿赛通 SecretKeyService SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LfoucBBqWy2GDaQFOGvWrX9aXVYx96rN2iOoQEfjOg6OJW5DskLASg4ZASeiGR0hhR-BFlnCKTXt3p3jN0EOEhst0Seg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：SecretKeyService
- **收录日期**：2024-05-23
- **PoC 状态**：Not yet public

## 描述

亿赛通中存在SQL注入漏洞，此漏洞是由于SecretKeyService未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSecretKeyService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7107.html
- https://www.secevery.com/toBugInfo?id=1823279260299862018
- https://cn-sec.com/archives/3056083.html
- https://www.yingjikeji.cn/sys-nd/660.html
